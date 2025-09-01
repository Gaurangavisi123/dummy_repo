#!/usr/bin/env python3
"""
Main application file for My New Project
Author: Gaurangavisi123
Date: September 1, 2025
"""

from fastapi import FastAPI
import uvicorn
import pandas as pd
import numpy as np

# Initialize FastAPI app
app = FastAPI(
    title="My New Project API",
    description="A sample API created with FastAPI",
    version="1.0.0"
)

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "Welcome to My New Project!",
        "author": "Gaurangavisi123",
        "version": "1.0.0"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy", "timestamp": pd.Timestamp.now().isoformat()}

@app.get("/data")
async def get_sample_data():
    """Get sample data"""
    # Create sample data
    data = {
        'id': range(1, 6),
        'name': ['Alice', 'Bob', 'Charlie', 'Diana', 'Eve'],
        'score': np.random.randint(50, 100, 5).tolist()
    }
    
    return {"data": data, "count": len(data['id'])}

@app.get("/stats")
async def get_statistics():
    """Get some basic statistics"""
    # Generate random statistics
    stats = {
        "mean": round(np.random.normal(75, 10), 2),
        "std": round(np.random.normal(15, 3), 2),
        "count": np.random.randint(100, 1000)
    }
    
    return {"statistics": stats}

def main():
    """Main function to run the application"""
    print("Starting My New Project...")
    print("Visit http://localhost:8000 to see the API")
    print("Visit http://localhost:8000/docs for API documentation")
    
    # Run the FastAPI application
    uvicorn.run(app, host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()
