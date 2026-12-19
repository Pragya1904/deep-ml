def wrongness(forecast, actual):
    # forecast, actual: temperatures, one per day
    # return how wrong the forecast was (0 = perfect)
    result = 0
    for i,x in enumerate(forecast):
        result +=  abs(x - actual[i]) **2
    return result / len(actual)
