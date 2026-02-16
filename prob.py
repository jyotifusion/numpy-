import numpy as np
price = np.array([100,200,378])
discount = 16
final_prices =  price -(price*discount/100)
print(final_prices)