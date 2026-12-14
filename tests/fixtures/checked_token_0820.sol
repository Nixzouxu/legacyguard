// SPDX-License-Identifier: MIT
pragma solidity 0.8.20;

// Fixture for tests: Solidity >= 0.8 reverts on overflow by default.
contract CheckedToken {
    mapping(address => uint256) public balances;

    function deposit(uint256 amount) external {
        balances[msg.sender] = balances[msg.sender] + amount;
    }
}
