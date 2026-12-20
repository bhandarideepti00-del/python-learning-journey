# Working with NumPy Arrays and Simple APIs

## Course

**Python for Data Science – PY0101EN**

Reference: [Cognitive Class](https://apps.cognitiveclass.ai/learning/course/course-v1:CognitiveClass+PY0101EN+v3/home)

## Overview

This module introduces NumPy, a Python library for numerical computing, and the fundamentals of working with Application Programming Interfaces (APIs).

NumPy provides efficient multidimensional arrays and mathematical operations. APIs allow applications to communicate and exchange information with other software systems.

## Learning Objectives

By completing this module, I aim to understand how to:

- Import and use the NumPy library.
- Create and manipulate one-dimensional arrays.
- Understand NumPy array data types and attributes.
- Perform indexing and slicing on arrays.
- Apply mathematical operations to NumPy arrays.
- Create and manipulate two-dimensional arrays.
- Perform matrix operations and dot products.
- Understand what APIs are and how they work.
- Send HTTP requests to an API.
- Receive and process JSON responses.
- Set up Python libraries required for API communication.

## Topics Covered

### 1. NumPy 1D Arrays

- Introduction to NumPy
- Creating arrays using `np.array()`
- Array data types
- Array attributes: `ndim`, `shape`, and `size`
- Indexing and slicing
- Array operations
- Universal functions
- Dot product

### 2. NumPy 2D Arrays

- Creating two-dimensional arrays
- Understanding rows and columns
- Array dimensions and shape
- Indexing and slicing
- Matrix addition and multiplication
- Element-wise operations
- Matrix multiplication using `np.dot()`
- Transposing arrays

### 3. Simple APIs

- Understanding APIs
- Understanding HTTP requests
- GET requests
- HTTP response status codes
- JSON responses
- Extracting information from API responses

### 4. API Setup

- Installing required libraries
- Importing the Requests library
- Understanding API endpoints
- Preparing HTTP requests
- Handling request errors

## Files in This Module

| File | Topics |
|---|---|
| `01_numpy_1d_arrays.py` | NumPy 1D arrays, indexing, slicing, and mathematical operations |
| `02_numpy_2d_arrays.py` | Two-dimensional arrays, matrix operations, and transposition |
| `03_simple_apis.py` | HTTP requests, API responses, and JSON |
| `04_api_setup.py` | Installing, importing, and configuring API-related libraries |

## Installation

Install the required libraries:

```bash
python -m pip install numpy requests
```

## How to Run

Execute the scripts from this directory:

```bash
python 01_numpy_1d_arrays.py
python 02_numpy_2d_arrays.py
python 03_simple_apis.py
python 04_api_setup.py
```

The API examples require an active internet connection.

## Progress

- [ ] NumPy 1D Arrays
- [ ] NumPy 2D Arrays
- [ ] Simple APIs
- [ ] API Setup
- [ ] Run and understand all examples

## Learning Approach

This module uses practical numerical examples to demonstrate NumPy operations and a public demonstration API to introduce communication between Python applications and external services.

The objective is to understand how numerical data is processed using NumPy and how external data can be accessed through APIs.