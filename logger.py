import pandas as pd
from datetime import datetime


class Logger:

    def __init__(self):
        self.data = []

    def log(self,
            neck,
            spine,
            score,
            posture,
            position,
            distance):

        self.data.append({

            "Time": datetime.now(),

            "Neck": neck,

            "Spine": spine,

            "Score": score,

            "Distance": distance,

            "Position": position,

            "Posture": posture

        })

    def save(self, filename):

        df = pd.DataFrame(self.data)

        df.to_csv(filename, index=False)

        return df