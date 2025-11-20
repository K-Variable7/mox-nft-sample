from src import mood_nft  # type: ignore

# Replace with your deployed contract address
CONTRACT_ADDRESS = "0x4C5fB668f00a083F682406E960Cf800cd1b0CD57"


def flip_mood():
    contract = mood_nft.at(CONTRACT_ADDRESS)
    contract.flip_mood(0)  # Assuming it takes token_id
    print(f"Mood flipped for token 0! Current mood: {contract.mood()}")


def moccasin_main():
    flip_mood()
