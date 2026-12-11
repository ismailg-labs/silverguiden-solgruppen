from datetime import datetime

import pytest
import requests

import silver_price


@pytest.fixture(autouse=True)
def reset_cache():
    silver_price.rensa_silverpris_cache()
    yield
    silver_price.rensa_silverpris_cache()


def skapa_api_svar(price):
    return {"success": True, "error": False, "dataSeries": [{"v": price}]}


def test_hamta_silverpris():
    from unittest.mock import Mock, patch

    response = Mock()
    response.json.return_value = skapa_api_svar(16.86)

    with patch("silver_price.requests.post", return_value=response):
        result = silver_price.hamta_silverpris()

    assert result == 16.86


def test_silver_price_cache():
    from unittest.mock import Mock, patch

    response = Mock()
    response.json.return_value = skapa_api_svar(16.86)

    with patch("silver_price.requests.post", return_value=response) as mock_post:
        silver_price.hamta_silverpris()
        silver_price.hamta_silverpris()

    assert mock_post.call_count == 1


def test_tidsstampel():
    from unittest.mock import Mock, patch

    response = Mock()
    response.json.return_value = skapa_api_svar(16.86)

    with patch("silver_price.requests.post", return_value=response):
        silver_price.hamta_silverpris()

    timestamp = silver_price.hamta_senast_hamtad()

    assert isinstance(timestamp, datetime)


def test_anslutningsfel():
    from unittest.mock import patch

    with patch(
        "silver_price.requests.post", side_effect=requests.exceptions.ConnectionError
    ):
        result = silver_price.hamta_silverpris()

    assert result is None


def test_ogiltigt_api_svar():
    from unittest.mock import Mock, patch

    response = Mock()
    response.json.return_value = {"success": False}

    with patch("silver_price.requests.post", return_value=response):
        result = silver_price.hamta_silverpris()

    assert result is None


def test_vardering_med_automatiskt_silver_price():
    from unittest.mock import Mock, patch

    from converter import calculate_metal_value, calculate_silver_weight

    response = Mock()
    response.json.return_value = skapa_api_svar(16.86)

    with patch("silver_price.requests.post", return_value=response):
        pris = silver_price.hamta_silverpris()

    vikt = calculate_silver_weight({"Daler": 1})
    resultat = calculate_metal_value(vikt, pris)

    assert resultat == pytest.approx(418.63)
