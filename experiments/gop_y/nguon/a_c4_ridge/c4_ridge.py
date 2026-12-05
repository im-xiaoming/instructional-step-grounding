'''Table C.4: OmniCosC of a closed-form ridge regression (no network training) from different inputs of a GT segment to
its teacher vector, and of a nearest-neighbour baseline. Same data, ridge, standardisation, lambda and metric as
libs/modeling/omni_ridge.py + benchmark/metrics.py; the "default" input is exactly segment_inputs() (the anchor, 69.52).
python c4_ridge.py OUT --teacher DIR'''
import argparse
import json
import os
import subprocess

import torch

from libs.core import cfg
from libs.datasets import make_dataset
from libs.modeling.omni_ridge import segment_inputs, RIDGE_LAMBDA
from benchmark.metrics import omni_student_teacher_scores
from train import apply_overrides

PAPER = {'text_step': 49.28, 'seg_mean': 67.77, 'default': 69.52, 'default+recipe': 70.58,
         'default+recipe+step': 71.12, 'knn50': 52.76}
INPUTS = {'text_step': ['step'], 'seg_mean': ['mean'], 'default': ['mean', 'max', 'glob'],
          'default+recipe': ['mean', 'max', 'glob', 'recipe'], 'default+step': ['mean', 'max', 'glob', 'step'],
          'default+recipe+step': ['mean', 'max', 'glob', 'recipe', 'step']}
LAMBDAS = [100.0, 1000.0, RIDGE_LAMBDA, 10000.0]


def collect(ds, pool):
    '''Per GT segment with a teacher (the rows fit_omni_ridge uses): mean / max of the features in the segment, video
    mean, text vector of the segment's step, mean text vector of the steps of the video's recipe, teacher vector.'''
    parts = {k: [] for k in ('mean', 'max', 'glob', 'step', 'recipe', 'teacher')}
    for i in range(len(ds)):
        x = ds[i]
        keep = x['omni_ok'][x['labels']]
        if not bool(keep.any()):
            continue
        inp = segment_inputs(x['feats']['visual'], x['feats']['audio'], x['segments'][keep])   # (n, 3 * 1536)
        d = inp.shape[1] // 3
        parts['mean'].append(inp[:, :d])
        parts['max'].append(inp[:, d:2 * d])
        parts['glob'].append(inp[:, 2 * d:])
        steps = torch.as_tensor(x['gt_steps'])[x['labels'][keep]]
        parts['step'].append(pool[steps])
        parts['recipe'].append(pool[x['cand']].mean(0, keepdim=True).expand(len(steps), -1))
        parts['teacher'].append(x['omni_seg'][x['labels'][keep]].float())
    return {k: torch.cat(v).float() for k, v in parts.items()}


def ridge_scores(tr, va, names, tmean, device):
    '''OmniCosC / OmniR@1 on val of W = (A^T A + lam I)^-1 A^T (Y - mean), A standardised on train, for every lambda.'''
    A = torch.cat([tr[k] for k in names], 1).to(device, torch.float64)
    mean, std = A.mean(0), A.std(0) + 1e-6
    A = (A - mean) / std
    Y = tr['teacher'].to(device, torch.float64) - tmean.to(device, torch.float64)
    AtA, AtY = A.T @ A, A.T @ Y
    X = (torch.cat([va[k] for k in names], 1).to(device, torch.float64) - mean) / std
    eye = torch.eye(A.shape[1], device=device, dtype=A.dtype)
    out = {}
    for lam in LAMBDAS:
        W = torch.linalg.solve(AtA + lam * eye, AtY)
        pred = torch.nn.functional.normalize((X @ W).float() + tmean.to(device), dim=-1).cpu()
        c, r1 = omni_student_teacher_scores([pred], [va['teacher']], tmean.cpu())
        out[f'{lam:g}'] = {'OmniCosC': float(c), 'OmniR@1': float(r1)}
    return out, A.shape[1]


def knn_scores(tr, va, names, k, tmean, device):
    '''Mean of the teacher vectors of the k train segments closest (cosine of the standardised inputs) to each val segment.'''
    A = torch.cat([tr[n] for n in names], 1).to(device)
    mean, std = A.mean(0), A.std(0) + 1e-6
    A = torch.nn.functional.normalize((A - mean) / std, dim=-1)
    X = torch.nn.functional.normalize((torch.cat([va[n] for n in names], 1).to(device) - mean) / std, dim=-1)
    T = tr['teacher'].to(device)
    preds = []
    for s in range(0, len(X), 512):
        idx = (X[s:s + 512] @ A.T).topk(k, dim=-1).indices          # (c, k)
        preds.append(torch.nn.functional.normalize(T[idx].mean(1), dim=-1).cpu())
    c, r1 = omni_student_teacher_scores([torch.cat(preds)], [va['teacher']], tmean.cpu())
    return {'OmniCosC': float(c), 'OmniR@1': float(r1)}


def main():
    p = argparse.ArgumentParser()
    p.add_argument('out')
    p.add_argument('--teacher', required=True, help='omni_emb_folder: train/<id>.npz, val/<id>.npz')
    a = p.parse_args()
    os.makedirs(a.out, exist_ok=True)
    device = torch.device('cuda')
    apply_overrides([f'dataset.omni_emb_folder={a.teacher}'])
    data_cfg = dict(cfg['dataset'], scale_factor=cfg['model']['scale_factor'],
                    regression_range=cfg['model']['regression_range'], backbone_arch=cfg['model']['backbone_arch'])
    train_ds = make_dataset('htstep', False, ['train'], **data_cfg)   # no random crop, as fit_omni_ridge
    val_ds = make_dataset('htstep', False, ['val_seen'], **data_cfg)
    n_feat = len(val_ds.data_list)
    val_ds.data_list = [v for v in val_ds.data_list if os.path.exists(os.path.join(a.teacher, 'val', v['id'] + '.npz'))]
    pool = torch.from_numpy(train_ds.pool_emb).float()
    tmean = torch.from_numpy(train_ds.omni_teacher_mean()).float()
    tr, va = collect(train_ds, pool), collect(val_ds, pool)
    out = {'code_commit': subprocess.run(['git', 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip(),
           'teacher': a.teacher, 'ridge_lambda_of_model': RIDGE_LAMBDA, 'train_videos': len(train_ds.data_list),
           'val_videos_with_features': n_feat, 'val_videos_with_teacher': len(val_ds.data_list),
           'train_segments': len(tr['teacher']), 'val_segments': len(va['teacher']), 'rows': {}}
    print({k: v for k, v in out.items() if k != 'rows'}, flush=True)
    for name, names in INPUTS.items():
        res, dim = ridge_scores(tr, va, names, tmean, device)
        out['rows'][name] = {'inputs': names, 'dim': dim, 'by_lambda': res, 'paper': PAPER.get(name)}
        print(name, dim, {lam: round(r['OmniCosC'], 2) for lam, r in res.items()}, 'bài', PAPER.get(name), flush=True)
    for k in (10, 50, 100):
        for space in ('default', 'seg_mean'):
            key = f'knn{k}' + ('' if space == 'default' else '_seg_mean')
            r = knn_scores(tr, va, INPUTS[space], k, tmean, device)
            out['rows'][key] = {'inputs': INPUTS[space], 'k': k, 'result': r, 'paper': PAPER.get(key)}
            print(key, round(r['OmniCosC'], 2), 'bài', PAPER.get(key), flush=True)
    lam = f'{RIDGE_LAMBDA:g}'
    anchor = round(out['rows']['default']['by_lambda'][lam]['OmniCosC'], 2)
    out['anchor'] = {'paper': 69.52, 'now': anchor, 'ok': abs(anchor - 69.52) < 0.005}
    with open(os.path.join(a.out, 'c4_ridge.json'), 'w') as f:
        json.dump(out, f, indent=1)
    print('ANCHOR', 'OK' if out['anchor']['ok'] else 'LỆCH', anchor, flush=True)


if __name__ == '__main__':
    main()
