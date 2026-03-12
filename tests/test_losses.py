import torch
import pytest

from parnet.losses import MultinomialNLLLoss


def test_multinomial_nll_loss_forward_returns_scalar_and_mask():
    counts = torch.randint(0, 10, size=(2, 3, 11))
    logits = torch.randn(2, 3, 11)
    loss_fn = MultinomialNLLLoss(min_height=3)

    nll, min_height_map = loss_fn(counts, logits)

    assert nll.ndim == 0
    assert torch.isfinite(nll)
    assert min_height_map.shape == (2, 3)
    assert min_height_map.dtype == torch.bool


def test_min_height_map_tracks_per_task_threshold():
    counts = torch.tensor(
        [
            [[0, 1, 2, 1], [0, 4, 1, 0]],
            [[0, 2, 1, 2], [3, 0, 0, 0]],
        ]
    )
    logits = torch.zeros_like(counts, dtype=torch.float32)
    loss_fn = MultinomialNLLLoss(min_height=3)

    _, min_height_map = loss_fn(counts, logits)

    expected = torch.tensor([[False, True], [False, True]])
    assert torch.equal(min_height_map, expected)


def test_loss_raises_for_nan_logits(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)

    counts = torch.randint(0, 10, size=(1, 2, 5))
    logits = torch.randn(1, 2, 5)
    logits[0, 0, 0] = torch.nan
    loss_fn = MultinomialNLLLoss(min_height=3)

    with pytest.raises(ValueError, match='Logits contain NaN or Inf values.'):
        loss_fn(counts, logits)
