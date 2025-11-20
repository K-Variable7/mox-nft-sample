import pytest
from src import basic_nft  # type: ignore
from src import mood_nft  # type: ignore


@pytest.fixture(scope="function")
def basic_nft_contract():
    """Deploy the basic NFT contract to the active network."""
    contract = basic_nft.deploy()
    return contract


@pytest.fixture(scope="function")
def mood_nft_contract():
    """Deploy the mood NFT contract with sample URIs."""
    happy_uri = "data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTAwIiBoZWlnaHQ9IjEwMCI+PGNpcmNsZSBjeD0iNTAiIGN5PSI1MCIgcj0iNDAiIGZpbGw9InllbGxvdyIvPjx0ZXh0IHg9IjUwIiB5PSI1NSIgZm9udC1zaXplPSIxNiIgdGV4dC1hbmNob3I9Im1pZGRsZSIgZmlsbD0iYmxhY2siPkhhcHB5PC90ZXh0Pjwvc3ZnPg=="
    sad_uri = "data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTAwIiBoZWlnaHQ9IjEwMCI+PGNpcmNsZSBjeD0iNTAiIGN5PSI1MCIgcj0iNDAiIGZpbGw9ImJsdWUiLz48dGV4dCB4PSI1MCIgeT0iNTUiIGZvbnQtc2l6ZT0iMTYiIHRleHQtYW5jaG9yPSJtaWRkbGUiIGZpbGw9ImJsYWNrIj5TYWQ8L3RleHQ+PC9zdmc+"
    contract = mood_nft.deploy(happy_uri, sad_uri)
    return contract
