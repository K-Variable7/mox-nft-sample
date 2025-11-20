# Mox NFT Project
- This is a sample NFT project using the Moccasin framework.
- It demonstrates how to create, deploy, and test an NFT smart contract using Moccasin.
- The project includes a simple ERC-721 contract and associated tests.

## Purpose
- This project demonstrates how to create, deploy, and test an NFT smart contract using the Moccasin framework.
- It serves as a learning resource for developers interested in building NFT projects with Moccasin, getting familiar with its features and capabilities, and understanding best practices for smart contract development and testing.
- It also provides a foundation for developers to build upon and customize for their own NFT projects.
- This project will show the differences between IPFS and on-chain metadata storage for NFTs, as well as how to implement both methods using Moccasin.

## Notes
- This project is intended for educational purposes and may not be suitable for production use without further modifications and security audits.
- Developers should review and understand the code before deploying it to a live network and consider additional features or optimizations based on their specific use cases.
- For documentation, please run `mox --help` or visit [the Moccasin documentation](https://cyfrin.github.io/moccasin)_

## Testing
- Run tests with `mox test`
- Tests cover contract deployment, minting, and metadata retrieval for both IPFS and on-chain storage methods.
- Ensure you have the necessary dependencies installed and a local blockchain environment set up for testing.
- Tests are written using the Moccasin testing framework and can be found in the `tests` directory.
- You can customize and extend the tests to cover additional scenarios as needed for your specific use case.
- Make sure to review the test cases to understand the expected behavior of the NFT contract and how to interact with it using Moccasin.
- We will be including stateful and stateless fuzz tests to ensure the robustness of the NFT contract under various conditions.
- We will also be testing the coverage of the contract to ensure all functions and scenarios are adequately tested.

## Dynamic SVGS: Happy / Sad 
- The project includes dynamic SVG generation for NFTs, allowing for on-chain storage of SVG images that can change based on certain conditions.
- The SVG images are generated using Python code and stored on-chain as part of the NFT metadata.
- The dynamic SVGs can represent different states or emotions, such as "happy" or "sad," based on specific criteria defined in the contract.
- This feature showcases the flexibility of on-chain metadata storage and the ability to create unique and interactive NFT experiences.
- Developers can customize the SVG generation logic to create their own dynamic images based on various factors or user interactions.

### TEST: 
for full coverage test run `mox test --coverage --cov-report term-missing`

### SVG FILES:
- SVG header : `data:image/svg+xml;base64,`