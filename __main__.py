from predict_model import predict
from scatterplot_model import scatterplot
from train_model import train
from dataPreproces_model import dataPreproces

doTrain = False
doCollectData = False

if doCollectData:
    dataPreproces.getData()

scatterplot.show()

if doTrain:
    train.train()

print(predict.predict())
