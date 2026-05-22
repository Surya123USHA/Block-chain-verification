// SPDX-License-Identifier: MIT
pragma solidity ^0.8.0;

/**
 * @title Certificate
 * @dev Store and verify certificate hashes on blockchain
 */
contract Certificate {
    
    // Mapping to store certificate hashes
    mapping(string => bool) public certificateHashes;
    
    // Array to store all hashes (for enumeration)
    string[] public allHashes;
    
    // Event emitted when a certificate is stored
    event CertificateStored(string certHash, uint256 timestamp);
    
    // Event emitted when a certificate is verified
    event CertificateVerified(string certHash, bool isValid);
    
    /**
     * @dev Store a certificate hash on the blockchain
     * @param _hash The SHA-256 hash of the certificate
     */
    function storeHash(string memory _hash) public {
        require(bytes(_hash).length > 0, "Hash cannot be empty");
        require(!certificateHashes[_hash], "Certificate already exists");
        
        certificateHashes[_hash] = true;
        allHashes.push(_hash);
        
        emit CertificateStored(_hash, block.timestamp);
    }
    
    /**
     * @dev Verify if a certificate hash exists on the blockchain
     * @param _hash The SHA-256 hash to verify
     * @return bool True if certificate exists, false otherwise
     */
    function verifyHash(string memory _hash) public view returns (bool) {
        return certificateHashes[_hash];
    }
    
    /**
     * @dev Get the total number of certificates stored
     * @return uint256 Total count of certificates
     */
    function getCertificateCount() public view returns (uint256) {
        return allHashes.length;
    }
    
    /**
     * @dev Get a certificate hash by index
     * @param _index The index of the certificate
     * @return string The certificate hash
     */
    function getHashByIndex(uint256 _index) public view returns (string memory) {
        require(_index < allHashes.length, "Index out of bounds");
        return allHashes[_index];
    }
}
