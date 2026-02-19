# ANZA Neural Hub: Pro-Grade Derivatives Intelligence Platform

ANZA is a sophisticated, multi-process derivatives intelligence infrastructure built for the Indian market (NIFTY). It transforms raw market data into institutional-grade insights using a 4-layer architecture.

## 🏗 System Architecture

The platform operates as a "Process Tree" managed by **Supervisor**, ensuring high availability and CPU isolation for time-sensitive calculations.

### Master Process Tree
1. **Level 1: Market Data Engine (Async)** - Handles WebSocket connections, tick normalization, and OHLC aggregation.
2. **Level 2: Greeks Engine (Vectorized)** - CPU-bound worker using **NumPy + Numba** for JIT-accelerated Black-Scholes calculations across the entire option chain.
3. **Level 3: Structural & Strategy Engines** - Computes PCR, Max Pain, GEX, and complex signal biases (Trending vs. Mean Reverting).
4. **Level 4: AI Layer** - Generates periodic technical market commentary using **Gemini AI**.
5. **API Gateway** - FastAPI-powered bridge serving real-time data to the frontend via WebSockets and REST.

### Data Flow (IPC)
All processes communicate via a **Redis Data Bus**:
- `raw:*` - Normalized ticks and OHLC.
- `derived:*` - Greeks, GEX, and structural metrics.
- `signal:*` - Bias scores and AI commentary.

## 🛠 Tech Stack

- **Backend:** Python (FastAPI, Redis, NumPy, Numba, DuckDB, Polars).
- **Frontend:** React + Vite + Tailwind CSS + Framer Motion.
- **Infrastructure:** Docker, Redis Stack, Nginx, Supervisor.

## 🎨 Frontend Intelligence Terminal

The dashboard is designed with a **"FinanceFlow" Premium Aesthetic**:
- **Bento Grid Layout:** Modular glassmorphism cards.
- **Theme Engine:** 5 built-in professional themes (Obsidian, Blue, Cream, Mint, Beige).
- **Live Visuals:** Real-time GEX meters, AI Bias indicators, and animated strike ladders.

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Node.js & npm
- Redis Server

### Backend Setup
1. `cd backend`
2. `pip install -r requirements.txt`
3. Configure `.env` with your Angel One and Gemini credentials.
4. Start the infrastructure: `./scripts/start_all.sh`

### Frontend Setup
1. `cd frontend`
2. `npm install`
3. `npm run dev`

## 📊 Development Progress Summary

- [x] **Phase 1: Foundation Layer** - Multi-process bootstrap, Redis integration, and Mock WebSocket.
- [x] **Phase 2: Greeks Engine** - Vectorized Black-Scholes and GEX calculations.
- [x] **Phase 3: Strategy Cluster** - Bias engine and structural metric workers.
- [x] **Phase 4: AI Layer** - Gemini commentary integration.
- [x] **Phase 5: Elite UI** - Five-theme React dashboard with live data feed.

---
**Anza Intelligence: Designed for Quants, Built for Edge.**
