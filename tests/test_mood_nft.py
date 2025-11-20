import base64
import json


# ------------------------------------------------------------------
#                     TEST MOOD NFT DEPLOYMENT
# ------------------------------------------------------------------
def test_mood_nft_deployment(mood_nft_contract):
    """Test that the mood NFT deploys correctly."""
    # Check mood starts as happy
    assert mood_nft_contract.mood()


# ------------------------------------------------------------------
#                          TEST TOKEN URI
# ------------------------------------------------------------------
def test_token_uri(mood_nft_contract):
    """Test tokenURI returns correct base64 JSON."""
    token_uri = mood_nft_contract.tokenURI(0)
    assert token_uri.startswith("data:application/json;base64,")
    # Decode and check JSON contains expected fields
    import base64
    import json

    encoded_json = token_uri.split(",")[1]
    decoded_json = base64.b64decode(encoded_json).decode("utf-8")
    metadata = json.loads(decoded_json)
    assert metadata["name"] == "Mood NFT"
    assert "description" in metadata
    assert "attributes" in metadata
    assert "image" in metadata
    assert metadata["image"].startswith("data:image/svg+xml;base64,")


# ------------------------------------------------------------------
#                         TEST SVG TO URI
# ------------------------------------------------------------------
def test_svg_to_uri_empty(mood_nft_contract):
    """Test svg_to_uri with empty SVG to cover edge cases."""
    uri = mood_nft_contract.svg_to_uri("")
    assert uri.startswith("data:image/svg+xml;base64,")
    # Should be just the prefix, no chunks
    assert len(uri) == len("data:image/svg+xml;base64,")


# ------------------------------------------------------------------
#                          TEST FLIP MOOD
# ------------------------------------------------------------------
def test_flip_mood(mood_nft_contract):
    """Test flipping the mood."""
    initial_mood = mood_nft_contract.mood()
    assert initial_mood  # Starts happy

    mood_nft_contract.flip_mood()
    assert not mood_nft_contract.mood()

    mood_nft_contract.flip_mood()
    assert mood_nft_contract.mood()


# ------------------------------------------------------------------
#                  TEST TOKEN URI CHANGES W/ MOOD
# ------------------------------------------------------------------
def test_token_uri_changes_with_mood(mood_nft_contract):
    """Test that tokenURI changes when mood flips."""

    # Initially happy
    uri_happy = mood_nft_contract.tokenURI(0)
    encoded_json = uri_happy.split(",")[1]
    decoded_json = base64.b64decode(encoded_json).decode("utf-8")
    metadata_happy = json.loads(decoded_json)
    image_b64 = metadata_happy["image"].split(",")[1]
    svg_happy = base64.b64decode(image_b64).decode("utf-8")
    assert "yellow" in svg_happy  # Happy has yellow circle

    mood_nft_contract.flip_mood()
    uri_sad = mood_nft_contract.tokenURI(0)
    encoded_json = uri_sad.split(",")[1]
    decoded_json = base64.b64decode(encoded_json).decode("utf-8")
    metadata_sad = json.loads(decoded_json)
    image_b64 = metadata_sad["image"].split(",")[1]
    svg_sad = base64.b64decode(image_b64).decode("utf-8")
    assert "blue" in svg_sad  # Sad has blue circle


# ------------------------------------------------------------------
#                     TEST TOKEN URI SAD MOOD
# ------------------------------------------------------------------
def test_token_uri_sad_mood(mood_nft_contract):
    """Test tokenURI when mood is sad."""
    mood_nft_contract.flip_mood()  # Set to sad
    token_uri = mood_nft_contract.tokenURI(0)
    assert token_uri.startswith("data:application/json;base64,")
    # Decode and check image is sad (blue)
    encoded_json = token_uri.split(",")[1]
    decoded_json = base64.b64decode(encoded_json).decode("utf-8")
    metadata = json.loads(decoded_json)
    image_b64 = metadata["image"].split(",")[1]
    svg = base64.b64decode(image_b64).decode("utf-8")
    assert "blue" in svg


# ------------------------------------------------------------------
#                     TEST DEPLOY MOOD SCRIPT
# ------------------------------------------------------------------
def test_deploy_mood_script():
    """Test the deploy_mood script deploys the contract correctly."""
    from script.deploy_mood_nft import deploy_mood

    contract = deploy_mood()
    assert contract is not None
    assert hasattr(contract, "tokenURI")
    assert contract.mood()  # Should start happy
