# Credit Card Default Prediction System

An end-to-end Machine Learning application that predicts the likelihood of a credit card holder defaulting on their payment next month. The project features a robust **FastAPI backend** handling machine learning inference and a slick, responsive **Streamlit frontend web dashboard** for data entry and risk analysis. Both components are completely containerized using Docker.

---

## Architecture Overview

The system architecture cleanly separates concerns into two isolated Docker containers talking across a shared bridge network:

* **Frontend User Interface:** Developed with Streamlit, providing real-time validation form inputs, interactive scenarios/templates, and custom color-coded risk delta indicators.
* **Backend API Service:** High-performance FastAPI app powered by `uvicorn` and `uv` package manager that runs a Scikit-Learn pipeline (StandardScaler + Classification Model) to output default probabilities.

---

## Port and Network Mapping

To prevent local networking conflicts, the ports have been reconfigured away from standard defaults:

| Service | Internal Container Port | Host Port (Windows Machine) | Access URL |
| :--- | :--- | :--- | :--- |
| **FastAPI Backend** | `5000` | `5000` | [http://localhost:5000](http://localhost:5000) |
| **Streamlit UI** | `8000` | `8501` | [http://localhost:8501](http://localhost:8501) |

---

##  Project Directory Structure

```text
.
├── docker-compose.yml          # Coordinates multi-container builds & networking
├── Dockerfile                  # Production blueprint for FastAPI backend
├── Dockerfile.frontend         # Production blueprint for Streamlit frontend
├── pyproject.toml              # Project dependency tracking managed by uv
├── main.py                     # Entrypoint script for FastAPI
├── api/                        # Backend route logic
├── model/                      # Trained machine learning model artifacts
└── frontend/
    └── app.py                  # Streamlit Web UI application script