<p align="center">
  <img src="./assets/flight.svg" alt="Akhil Bisht · Backend systems and computer vision · Delhi, India" width="100%">
</p>

<p align="center">
  <a href="./Akhil.pdf"><img src="./assets/resume.svg" alt="Résumé (PDF)"></a>&nbsp;
  <a href="https://www.linkedin.com/in/akhil-bisht-834777188/"><img src="./assets/linkedin.svg" alt="LinkedIn"></a>&nbsp;
  <a href="mailto:bishtakhil303@gmail.com"><img src="./assets/email.svg" alt="Email Akhil"></a>
</p>

I study IT at **GGSIPU** (class of 2027) and build backend services in TypeScript. During my **AI/ML internship at WESEE**, I trained an aircraft detector that reached **95.5% mAP@0.5**.

## Selected projects

<a href="https://github.com/AkhilBisht-oops/Distributed-wallet-ledger-System-"><img align="right" width="19%" src="./assets/ledger.svg" alt="Wallet ledger repository"></a>

### [Distributed wallet & ledger](https://github.com/AkhilBisht-oops/Distributed-wallet-ledger-System-)

I built a double-entry ledger across two PostgreSQL shards. If a worker crashes after crediting a wallet, it can retry without paying twice. A [load test](https://github.com/AkhilBisht-oops/Distributed-wallet-ledger-System-#benchmark-results) ended with **zero balance mismatches across 93 wallets**.

[Transfer coordinator](https://github.com/AkhilBisht-oops/Distributed-wallet-ledger-System-/blob/main/src/services/saga-coordinator.ts) · [Crash recovery tests](https://github.com/AkhilBisht-oops/Distributed-wallet-ledger-System-/blob/main/tests/saga.test.ts)

<a href="https://github.com/AkhilBisht-oops/Aircraft-Detection-Analysis-"><img align="right" width="19%" src="./assets/vision.svg" alt="Aircraft detection repository"></a>

### [Aircraft vision pipeline](https://github.com/AkhilBisht-oops/Aircraft-Detection-Analysis-)

My Python API uses YOLO to detect aircraft and SAM to isolate them before predicting the airline and aircraft type. In 10 runs on an RTX 4050, **inference averaged 2.11 seconds per image**. Segmentation took 96% of that time.

[Inference pipeline](https://github.com/AkhilBisht-oops/Aircraft-Detection-Analysis-/blob/main/backend/app/ml/pipeline.py) · [Performance breakdown](https://github.com/AkhilBisht-oops/Aircraft-Detection-Analysis-/blob/main/TEST_RESULTS.md)

<a href="https://github.com/AkhilBisht-oops/Crypto-Trade-Simulator"><img align="right" width="19%" src="./assets/trading.svg" alt="Trading simulator repository"></a>

### [Real-time trading simulator](https://github.com/AkhilBisht-oops/Crypto-Trade-Simulator)

Traders practice with virtual funds and live Binance prices. In a load test, my Node.js and Socket.IO server delivered **1,031 updates per second** to **1,000 concurrent clients** over 30 seconds with no disconnects.

[Live demo](https://crypto-trade-simulator.vercel.app/) · [Trading engine](https://github.com/AkhilBisht-oops/Crypto-Trade-Simulator/blob/main/server/src/services/trade.service.js) · [Load test results](https://github.com/AkhilBisht-oops/Crypto-Trade-Simulator/blob/main/server/benchmark/results/01_websocket.json)

## Competitive programming

I placed **124th globally** in CodeChef Starters 225 and earned a **3-star** rating. I’ve solved **700+ problems** across [LeetCode](https://leetcode.com/u/AkhilBisht/), [CodeChef](https://www.codechef.com/users/akhilbeast) and [Codeforces](https://codeforces.com/profile/akhil_bisht).

<img src="./contribution-graph.svg" width="100%" alt="My GitHub contributions over the last 14 days">
