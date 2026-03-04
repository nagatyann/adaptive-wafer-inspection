# Adaptive Wafer Inspection System

This project simulates a semiconductor wafer inspection pipeline and improves inspection throughput using an adaptive two-stage detection algorithm.

## Features

- Synthetic wafer image generation
- Multi-defect simulation (particle / scratch)
- Two-stage inspection pipeline
- Adaptive threshold control
- Throughput benchmark
- Detection accuracy evaluation
- Parallel processing support

## Architecture

Image Generation → Stage1 Fast Detection → Stage2 Precise Detection → Adaptive Threshold Update

## Run

pip install -r requirements.txt
python main.py

## Output

- Throughput comparison graph
- Precision / Recall
- Confusion matrix

## Motivation

In semiconductor inspection systems, most wafers are defect-free.  
This project reduces unnecessary high-cost analysis by introducing a two-stage adaptive inspection algorithm.