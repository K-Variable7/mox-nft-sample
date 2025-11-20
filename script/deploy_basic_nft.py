from src import basic_nft  # type: ignore

PUG_URI = "QmXXaEPtHrb9uqcibSuDh5k96kaN85UuFJK5BeoN7kEXGC"


def deploy_basic_nft():
    contract = basic_nft.deploy()
    contract.mint(PUG_URI)
    token_uri = contract.tokenURI(0)
    print(f"Basic NFT deployed to {contract.address}")
    print(f"Token URI of token 0: {token_uri}")


def moccasin_main():
    deploy_basic_nft()
