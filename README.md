\# Bitcoin Raw Transaction Decoder (Python)



This project parses a raw Bitcoin transaction hex and extracts structural information directly from the binary format.



Instead of using blockchain explorer APIs, the goal was to understand how Bitcoin transactions are serialized at the protocol level.



\## Features

\- Detects SegWit marker

\- Parses CompactSize (varint) integers

\- Decodes version and input/output counts

\- Reads output values (satoshis → BTC)

\- Demonstrates little-endian integer decoding



\## Why I Built This

While learning about Bitcoin, I realized most tools abstract away how transactions actually exist on the network.  

I wanted to understand the real structure of a transaction rather than treating blockchain as a black box.



So I implemented a minimal parser that walks byte-by-byte through a serialized transaction and interprets its fields.



\## Concepts Explored

\- UTXO model

\- Transaction serialization

\- CompactSize integers

\- Little endian encoding

\- SegWit marker structure



\## Run



python bitcoin\_tx\_decoder.py



Paste any raw transaction hex to inspect its structure.



\## Note

This is intentionally a minimal educational parser and not a full validator.

The goal is understanding protocol structure, not replacing a full node.



