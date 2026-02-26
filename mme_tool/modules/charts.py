import matplotlib.pyplot as plt
import seaborn as sns
import os
from mme_tool.config import CHART_FOLDER

def save_chart(df, x, y, name):
    plt.figure()
    sns.barplot(data=df, x=x, y=y)
    path = os.path.join(CHART_FOLDER, name)
    plt.savefig(path, bbox_inches="tight")
    plt.close()
    return path
