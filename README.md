# Retail-Robot-Deployment-System

![Real-world Deployment Demo](./media/demo_leshi.gif)

## Overview
This repository contains the data pipeline and edge-deployment configurations for a vision-language-action (VLA) and ACT based intelligent retail robot. 
The system integrates multi-modal data acquisition, kinematics bounding, and model inference on a physical robotic platform.

**Note:** Core algorithm scripts (e.g., ACT, Pi0.5 architectures) are proprietary to the platform. This repository focuses strictly on the **data engineering pipeline** and **hardware deployment layer**.

## Hardware & Environment
* **Computing Edge:** ROG Zephyrus G16 (RTX 4070)
* **OS:** Ubuntu 22.04 LTS (Physical Dual-boot)
* **Sensors:** 4-Channel Synchronized Intel RealSense Cameras
* **Robot:** DOBOT XTrainer Bimanual System

## Repository Structure

### 1. `data_pipeline/`
Contains automated batch processing scripts to convert 2000+ real-world teleoperation episodes into standard formats (HDF5 / LeRobot v2.1) required by downstream heterogeneous models.
* `batch_convert_pipeline.py`: Orchestrates the raw multi-modal data (images + joint states) conversion process.

### 2. `deployment_scripts/`
Contains the execution layer scripts for physical deployment.
* `run_control.py`: Manages multi-threaded sensor acquisition and enforces Cartesian space safety bounding (XYZ workspace limitations).
* `run_inference.py`: Executes closed-loop model inference with robust image validation and state-latching logic.
* `model_train.py`: Configuration entry for model fine-tuning workflows.

## Setup Instructions
```bash
conda create -n retail_robot python=3.8
conda activate retail_robot
pip install -r requirements.txt
