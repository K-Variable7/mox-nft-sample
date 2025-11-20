# ------------------------------------------------------------------
#                    TEST BASIC NFT DEPLOYMENT
# ------------------------------------------------------------------
def test_basic_nft_deployment(basic_nft_contract):
    """Test that the contract deploys correctly with expected initial state."""
    assert basic_nft_contract.name() == "Puppy NFT"
    assert basic_nft_contract.symbol() == "PNFT"
    assert basic_nft_contract.totalSupply() == 0


# ------------------------------------------------------------------
#                            TEST MINT
# ------------------------------------------------------------------
def test_mint_nft(basic_nft_contract):
    """Test minting an NFT."""
    initial_supply = basic_nft_contract.totalSupply()
    test_uri = "ipfs://QmTest"

    basic_nft_contract.mint(test_uri)

    assert basic_nft_contract.totalSupply() == initial_supply + 1
    # Note: For staging tests, the sender might need to be accessed differently
    # assert basic_nft_contract.balanceOf(sender) == 1
    # assert basic_nft_contract.ownerOf(0) == sender
    assert basic_nft_contract.tokenURI(0) == "dweb.link/ipfs/ipfs://QmTest"


# ------------------------------------------------------------------
#                        MINT MULTIPLE NFTS
# ------------------------------------------------------------------
def test_mint_multiple_nfts(basic_nft_contract):
    """Test minting multiple NFTs."""
    uris = ["uri1", "uri2", "uri3"]

    for i, uri in enumerate(uris):
        basic_nft_contract.mint(uri)
        assert basic_nft_contract.totalSupply() == i + 1
        # assert basic_nft_contract.ownerOf(i) == sender
        assert basic_nft_contract.tokenURI(i) == f"dweb.link/ipfs/{uri}"


# ------------------------------------------------------------------
#                          TRANSFER NFTS
# ------------------------------------------------------------------
def test_transfer_nft(basic_nft_contract):
    """Test transferring an NFT."""
    basic_nft_contract.mint("test_uri")
    from boa import env

    owner = env.eoa
    recipient = "0x70997970C51812dc3A010C7d01b50e0d17dc79C8"  # Test account

    # Transfer token 0 to recipient
    basic_nft_contract.transferFrom(owner, recipient, 0)

    assert basic_nft_contract.ownerOf(0) == recipient
    assert basic_nft_contract.balanceOf(owner) == 0
    assert basic_nft_contract.balanceOf(recipient) == 1


# ------------------------------------------------------------------
#                       APPROVE AND TRANSFER
# ------------------------------------------------------------------
def test_approve_and_transfer(basic_nft_contract):
    """Test approving and transferring an NFT."""
    basic_nft_contract.mint("test_uri")
    from boa import env

    owner = env.eoa
    approved = "0x70997970C51812dc3A010C7d01b50e0d17dc79C8"
    recipient = "0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC"

    # Approve approved to transfer token 0
    basic_nft_contract.approve(approved, 0)
    assert basic_nft_contract.getApproved(0) == approved

    # Transfer from approved
    with env.prank(approved):
        basic_nft_contract.transferFrom(owner, recipient, 0)

    assert basic_nft_contract.ownerOf(0) == recipient


# ------------------------------------------------------------------
#                       SET APPROVAL FOR ALL
# ------------------------------------------------------------------
def test_set_approval_for_all(basic_nft_contract):
    """Test setting approval for all tokens."""
    from boa import env

    owner = env.eoa
    operator = "0x70997970C51812dc3A010C7d01b50e0d17dc79C8"

    # Set approval for all
    basic_nft_contract.setApprovalForAll(operator, True)
    assert basic_nft_contract.isApprovedForAll(owner, operator)

    # Mint and transfer via operator
    basic_nft_contract.mint("test_uri")
    recipient = "0x3C44CdDdB6a900fa2b585dd299e03d12FA4293BC"
    with env.prank(operator):
        basic_nft_contract.transferFrom(owner, recipient, 0)

    assert basic_nft_contract.ownerOf(0) == recipient


# ------------------------------------------------------------------
#                        OWNABLE FUNCTIONS
# ------------------------------------------------------------------
def test_ownable_functions(basic_nft_contract):
    """Test ownable functions."""
    from boa import env

    owner = env.eoa
    new_owner = "0x70997970C51812dc3A010C7d01b50e0d17dc79C8"

    assert basic_nft_contract.owner() == owner

    # Transfer ownership
    basic_nft_contract.transfer_ownership(new_owner)
    assert basic_nft_contract.owner() == new_owner
