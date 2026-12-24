<img src="./systems.svg" width="100%" alt="Akhil Bisht — Backend systems and computer vision">

<p align="center">
  <a href="https://github.com/AkhilBisht-oops/AkhilBisht-oops#selected-projects"><img src="./portfolio.svg" width="22%" alt="Portfolio"></a> &nbsp;
  <a href="https://www.linkedin.com/in/akhil-bisht-834777188/"><img src="./network.svg" width="22%" alt="LinkedIn"></a> &nbsp;
  <a href="mailto:bishtakhil303@gmail.com"><img src="./talk.svg" width="22%" alt="Let's Talk"></a>
</p>

I'm **Akhil**, an IT student at **GGSIPU, Delhi** (class of 2027). I build backend services in TypeScript and computer vision pipelines in Python. At **WESEE**, I trained an aircraft detector that reached **95.5% mAP@0.5** and served it through FastAPI.

One of my favorite tests starts by crashing a worker. A wallet has just received ₹12, but the transfer still says `CREDIT_PENDING`. **What happens when the worker tries again?**

<details>
<summary><strong>Trace the retry across two PostgreSQL shards</strong></summary>

<p>The coordinator retries the same transfer. The destination shard already has a record of the credit, so the coordinator can finish the transfer without paying twice.</p>

<table>
<tr><th>State</th><th>Source wallet</th><th>Destination wallet</th></tr>
<tr><td>Before transfer</td><td>₹50</td><td>₹0</td></tr>
<tr><td>After recovery</td><td>₹38</td><td>₹12</td></tr>
</table>

<p>The <a href="https://github.com/AkhilBisht-oops/Distributed-wallet-ledger-System-/blob/main/tests/saga.test.ts#L124-L161">test assertions</a> also check that the source wallet has no funds left on hold.</p>

</details>

[Résumé](https://github.com/AkhilBisht-oops/AkhilBisht-oops/blob/main/Akhil.pdf) · [All repositories](https://github.com/AkhilBisht-oops?tab=repositories)

## Selected projects

| Project | What I built and tested |
| :--- | :--- |
| [**Distributed wallet**](https://github.com/AkhilBisht-oops/Distributed-wallet-ledger-System-) | A double-entry ledger that moves money between PostgreSQL shards. After a load test, [all 93 wallet balances reconciled](https://github.com/AkhilBisht-oops/Distributed-wallet-ledger-System-#benchmark-results). |
| [**Tomato Live Dispatch**](https://github.com/AkhilBisht-oops/tomato-live-dispatch) | A FastAPI service that reserves a nearby rider’s delivery slot for 30 seconds. The simulator fills all 200 slots across 100 riders before pickup. |
| [**Trading simulator**](https://github.com/AkhilBisht-oops/Crypto-Trade-Simulator) | A [paper trading app](https://crypto-trade-simulator.vercel.app/) with live prices. In a [30-second WebSocket test](https://github.com/AkhilBisht-oops/Crypto-Trade-Simulator/blob/main/server/benchmark/results/01_websocket.json), 1,000 clients received 31,000 updates with zero disconnects. |
| [**Aircraft recognition**](https://github.com/AkhilBisht-oops/Aircraft-Detection-Analysis-) | YOLO locates the aircraft, SAM isolates it, and two classifiers identify the airline and aircraft type. The [10-run benchmark](https://github.com/AkhilBisht-oops/Aircraft-Detection-Analysis-/blob/main/TEST_RESULTS.md) averaged 2.11 seconds per image on an RTX 4050. |

## Toolbox

**Backend** &nbsp; `TypeScript` `Python` `FastAPI` `PostgreSQL` `PostGIS` `Redis Streams` `Docker`  
**Vision** &nbsp; `PyTorch` `YOLO` `Segment Anything` `CUDA`

## Competitive programming

I've solved **700+ problems** across [LeetCode](https://leetcode.com/u/AkhilBisht/), [CodeChef](https://www.codechef.com/users/akhilbeast) and [Codeforces](https://codeforces.com/profile/akhil_bisht). I placed **124th globally** in CodeChef Starters 225.

<img width="100%" src="./contribution-graph.svg" alt="Recent GitHub contributions">
