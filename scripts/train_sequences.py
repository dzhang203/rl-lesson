"""Run with uv run python scripts/train_sequences.py. Only store legal next-action probabilities."""

import json
import numpy as np
import torch
from torch import nn
from rl_lesson.sequences import cache, states, truth


class Policy(nn.Module):
    def __init__(self, kind):
        super().__init__()
        self.kind = kind
        if kind == "Counts":
            self.linear = nn.Linear(2, 1)
        else:
            self.token = nn.Embedding(2, 12)
            self.pos = nn.Parameter(torch.randn(4, 12) * 0.2)
            self.price = nn.Linear(1, 12)
            self.block = nn.TransformerEncoderLayer(12, 3, 24, dropout=0, batch_first=True)
            self.out = nn.Linear(12, 1)

    def forward(self, x, d):
        if self.kind == "Counts":
            return self.linear(torch.cat([x.sum(1, keepdim=True).float(), d], 1))
        h = self.token(x) + self.pos
        if self.kind == "Transformer":
            h = h + self.price(d)[:, None, :]
        h = self.block(h, src_mask=torch.triu(torch.ones(4, 4, dtype=torch.bool), 1))
        y = self.out(h[:, -1])
        return y - 0.9 * d if self.kind == "Hybrid" else y


def main():
    torch.manual_seed(21)
    torch.set_num_threads(1)
    x = torch.tensor(states).repeat(3, 1)
    price = torch.arange(-1, 2).repeat_interleave(16).float()[:, None]
    p = np.concatenate([truth(i) for i in (3, 4, 5)])
    y = torch.tensor(np.random.default_rng(22).binomial(200, p) / 200, dtype=torch.float32)[:, None]
    data = {}
    for name in ["Counts", "Transformer", "Hybrid"]:
        model = Policy(name)
        opt = torch.optim.AdamW(model.parameters(), lr=0.025)
        for _ in range(250):
            opt.zero_grad()
            loss = nn.functional.binary_cross_entropy_with_logits(model(x, price), y)
            loss.backward()
            opt.step()
        with torch.no_grad():
            data[name] = {
                i: torch.sigmoid(model(x[:16], torch.full((16, 1), float(i - 4))))
                .flatten()
                .tolist()
                for i in range(2, 7)
            }
    cache.write_text(json.dumps(data, indent=2) + "\n")


if __name__ == "__main__":
    main()
