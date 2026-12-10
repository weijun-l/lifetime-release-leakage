# SPDX-License-Identifier: Apache-2.0
"""Log-probability of each candidate answer under a causal language model.

l(s | c) = ln P(answer = s | c), summed over the answer's tokens. The encoded prompt is cached
and shared by all candidates.
"""

import torch
from transformers import AutoModelForCausalLM, AutoTokenizer


def pick_device():
    if torch.cuda.is_available():
        return "cuda"
    if torch.backends.mps.is_available():
        return "mps"
    return "cpu"


class Scorer:
    def __init__(self, model, revision=None, device=None):
        self.device = device or pick_device()
        self.revision = revision or "main"
        self.tok = AutoTokenizer.from_pretrained(model, revision=revision)
        self.model = AutoModelForCausalLM.from_pretrained(
            model, revision=revision, dtype=torch.float32 if self.device == "cpu" else torch.bfloat16,
        ).to(self.device).eval()
        self.cache, self.ids, self.last = None, [], None

    def _forward(self, ids):
        out = self.model(torch.tensor([ids], device=self.device), past_key_values=self.cache, use_cache=True)
        self.cache = out.past_key_values
        return out.logits[0].float().log_softmax(-1)

    def _encode(self, text):
        prompt = self.tok.apply_chat_template(
            [{"role": "user", "content": text}], tokenize=False,
            add_generation_prompt=True, enable_thinking=False)
        return self.tok(prompt, add_special_tokens=False).input_ids

    @torch.inference_mode()
    def answer_logprobs(self, text, candidates):
        ids = self._encode(text)
        k = 0  # reuse the cached tokens shared with the previous prompt
        while k < min(len(ids), len(self.ids)) - 1 and ids[k] == self.ids[k]:
            k += 1
        if k == 0:
            self.cache = None
        else:
            self.cache.crop(k)
        self.last, self.ids = self._forward(ids[k:])[-1], ids

        scores = []
        for c in candidates:
            z = self.tok(c, add_special_tokens=False).input_ids
            logp = self.last[z[0]]
            if len(z) > 1:
                rest = self._forward(z[:-1])
                logp = logp + sum(rest[j, z[j + 1]] for j in range(len(z) - 1))
                self.cache.crop(len(ids))
            scores.append(logp.item())
        return scores
