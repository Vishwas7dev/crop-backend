from fastapi import FastAPI

app = FastAPI()

# Home route
@app.get("/")
def home():
    return {"message": "Smart Crop Backend Running"}

# Crop Recommendation API
@app.post("/recommend-crop")
def recommend_crop(soil: str, rainfall: float, temperature: float, land_area: float):

    # simple dummy logic (real ML later)
    if soil.lower() == "loamy":
        crop = "Wheat"
        yield_estimate = 3 * land_area
        profit = yield_estimate * 2000
    elif soil.lower() == "clayey":
        crop = "Rice"
        yield_estimate = 4 * land_area
        profit = yield_estimate * 1800
    else:
        crop = "Maize"
        yield_estimate = 2.5 * land_area
        profit = yield_estimate * 1500

    return {
        "recommended_crop": crop,
        "expected_yield": yield_estimate,
        "estimated_profit": profit
    }
