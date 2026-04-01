from fastapi import FastAPI
import pandas as pd
from fraud_detection import build_graph, detect_fraud

app = FastAPI()

# Load dataset
data = pd.read_csv("data/claims.csv")

@app.get("/")
def home():
    return {"message": "Insurance Fraud Detection API"}

@app.get("/network")
def get_network():

    graph = build_graph(data)

    nodes = list(graph.nodes())
    edges = list(graph.edges())

    return {
        "nodes": nodes,
        "edges": edges
    }

@app.get("/fraud")
def fraud_detection():

    graph = build_graph(data)

    suspicious = detect_fraud(graph)

    return {
        "suspicious_entities": suspicious
    }
