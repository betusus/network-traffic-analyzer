# Network Traffic Analysis Tool (In Progress)

Analyzing network traffic with machine learning, starting with port scan detection.

## Progress
- [x] Extract flow features from packet captures (NFStream)
- [x] Basic port statistics
- [ ] Prepare training data (CICIDS2017)
- [ ] Train and evaluate a model

## Usage
    pip install nfstream pandas
    python extract_flows.py capture.pcapng