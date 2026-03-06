from pathlib import Path

import pytest
import torch


MODEL_FILES = sorted((Path(__file__).resolve().parents[1] / 'models').glob('*.pt'))


@pytest.mark.parametrize('model_path', MODEL_FILES, ids=lambda p: p.name)
def test_model_checkpoint_can_run_inference(model_path):
    model = torch.load(model_path, map_location='cpu', weights_only=False)

    output = model.predict_from_sequence('A' * 50)

    assert isinstance(output, dict)
    assert 'total' in output
    assert output['total'].ndim == 3
    assert output['total'].shape[0] == 1
    assert output['total'].shape[-1] == 50
