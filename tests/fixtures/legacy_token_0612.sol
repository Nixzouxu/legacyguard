// SPDX-License-Identifier: MIT
pragma solidity 0.6.12;

// Fixture for tests: arithmetic WITHOUT overflow protection (pre-0.8 semantics).
contract LegacyToken {
    mapping(address => uint256) public balances;

    function deposit(uint256 amount) external {
        // no SafeMath, no check: wraps silently in Solidity < 0.8
        balances[msg.sender] = balances[msg.sender] + amount;
    }
}
