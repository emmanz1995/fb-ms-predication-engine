from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from src.predict.predict import predict

class PredictedTransaction(BaseModel):
    price: float
    category: str

class PredictionModel(BaseModel):
    predicted_next_transaction: PredictedTransaction

class PredictionReqBody(BaseModel):
    account_id: str
    
    
app = FastAPI()

origins = [
    "http://localhost",
    "http://localhost:8083",
    "http://localhost:8081",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {
        "message": "Welcome to the prediction engine service"
    }

@app.post("/api/v1/predict")
async def predict_transactions(payload: PredictionReqBody):
    #TODO: get access token from middleware 
    token = "eyJhbGciOiJSUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySWQiOiIyNzRlZGUzZS1mNzZjLTRlNjgtYmMxZC1iMDc4YjdhMTAxY2UiLCJ1c2VybmFtZSI6ImVtbWFuejk1IiwiaWF0IjoxNzk2MTU5NDQ3LCJleHAiOjE3OTYyNDU0NDcsImF1ZCI6ImZiLWF1ZC1hcGkiLCJpc3MiOiJmYi1pc3MtYXV0aCJ9.l5Zxr_S7FxC26INkOysklPkQL7rAkdwud1dXCXTTPz23ylwo_kBR17PgVFWDcmAubi4dbRz42SllPQAbpD6QAra8IzMVhXSf3YC6T4nBKDBiHwLezZW6XuweDS2HdEvOALNxyoqUBGNE6740XehudgYkhwdwDNC7wunYWkmIwhn_pBVDzoTlyzXCAbWqgWrwBtC_xlh8kR2Gjt-WZAHIK5hcBfSTCsqJpV82KWiG2mnOnqWtyZCPJ7GmXsKwYJwqKyhAfbESMcJMe9zLaSSzdtf30mxcfewGUOZhiNMeh-jmY5c4R9EOlZwSOvc9mX7nmHgdoMmM6hIdTqNGkhXeUAL6xTogNKL0G-gHWVW_NGFk2zfb3hUFs7ETLaoZ_bjsQKZii8GjvgtAL_5NVxsAoqYFgedDDr5AGpbBGe5H0afhDJJT4BgfDUTUi8rc9YvnuSNHtQUO7MCPMKrp2u4Pl0oXEvICrVHo0oyudKkNED5YdFAEcGPZaIGKPmKfNrx151_YQBZsxfh2xJkRECrcpZ52Uibr4pzPBqgUfrnu7UZxK7bV8GNpcbWaLI1-rAX3whHnfua4LfXuvaiLF3afvjsWeZ4azsW1t7p7zhjNQLd-p4UIYxtJ3bDVfPyWjpo7jXQ7Ad7vAXJDrJfm9K8Jkcr9NfAptwIy7AGoTj1sh78"
    account_id = payload.account_id
    predicted_transactions = await predict(account_id, token)
    return {"response": predicted_transactions}

def main() -> None:
    print("Main starting point")


if __name__ == "__main__":
    app.setup()