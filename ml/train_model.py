from database.connection import init_db
from utils.data import records_frame
from ml.predictor import train_model

if __name__ == "__main__":
    init_db()
    data = records_frame()
    if data.empty:
        print("No database records found. Import or add energy records first.")
    else:
        scores, winner = train_model(data)
        print("Model comparison:", scores)
        print("Selected model:", winner)
