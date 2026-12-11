// SPDX-License-Identifier: MIT
pragma solidity ^0.8.39;

contract DzContract {
    event MessageLogged(string message);

    constructor() {
        emit MessageLogged("DzContract deployed successfully!");
    }
}
