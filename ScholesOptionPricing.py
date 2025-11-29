import math
from scipy.stats import norm

#explains how much an option should cost based on various factors

S = 45 # Underlying price
K = 40 # Option strike price (option to purchase at $40 regardless of current stock price)
T = 0.5 #Option expires in 0.5 years
r = 0.1# Risk-free interest rate
sigma = 0.2# Volatility of the underlying stock

d1 = (math.log(S / K) + (r + 0.5 * sigma ** 2) * T) / (sigma * math.sqrt(T))
#how likely the it is the option will be profitable at expiration (exceed the strike price after adjusting for growth and volatility)

d2 = d1 - sigma * math.sqrt(T)
#probably of ending in the money under risk-neutral pricing (ending in the money means stock price exceeds strike price therefore option is profitable)


#Call option lets you buy a stock at a designated price - if your call price is 100 and the stock is 150, you can buy at 100 and immediately have 50 profit
#Put option lets you sell a stock at a designated price - if your put price is 100 and the stock is 50, you can sell at 100 and immediately have 50 profit
#In the money means that exercising the option would lead to a profit
#Examples would be the situations above - both times the options are in the money because exercising them would lead to a profit

###An option could still be valuable even if its not in the money - Say you can buy at 40 but its 35 right now. The stock may go above 40 before the option expires, so there is still value in holding the option

#Black Scholes equations take market data to estimate a fair price to pay for an option

#Options sellers charge a premium for taking on the risk of selling you the option

#Option buying has nearly limitless upside (stock can go up infinitely) but limited downside (you can only lose what you paid for the option)
#Option selling has limited upside (you can only gain the premium paid for the option) but nearly limitless downside (stock can go up infinitely)


call = (S * norm.cdf(d1)) - (K * math.exp(-r * T) * norm.cdf(d2)) #ND1 is probability the option will be exercised
#expected value weighted by the probability its worth it, subtracted by the present-discounted cost of paying the strike price later
put = (K * math.exp(-r * T) * norm.cdf(-d2)) - (S * norm.cdf(-d1))#ND2 is probability the stock will finish above the strike price
#expected benefit of selling at strike subtraced by expected loss of holding the stock

delta_call = norm.cdf(d1) #how much the call price rises if the stock goes up $1
delta_put = delta_call - 1 #how much the put price falls if the stock goes up $1

gamma = norm.pdf(d1) / (S * sigma * math.sqrt(T)) #rate of change of delta

vega = S * norm.pdf(d1) * math.sqrt(T) #how much the option price changes by 100% volatility change
vega1pct = vega * 0.01 #how much the option price changes if the volatility increases by 1%.

theta_call = (
    -(S * norm.pdf(d1) * sigma) / (2 * math.sqrt(T))
    - r * K * math.exp(-r*T) * norm.cdf(d2)
) #how much value the option loses per day - call theta is usually negative since options lose value as they near expiration

theta_put = (
    -(S * norm.pdf(d1) * sigma) / (2 * math.sqrt(T))
    + r * K * math.exp(-r*T) * norm.cdf(-d2)
)

rho_call = K * T * math.exp(-r*T) * norm.cdf(d2) #positive - how the option value changes when interest rates rise
rho_put = -K * T * math.exp(-r*T) * norm.cdf(-d2) #negative - how the option value changes when interest rates rise


print(f"Call Price: ${call:.2f}")
print(f"Put Price: ${put:.2f}")
print(f"d1: {d1:.4f}")
print(f"d2: {d2:.4f}")
print()
print()
print("---- Greeks ----")
print(f"Delta (Call - how much call price rises per $1 increase in stock price): {delta_call:.4f}")
print(f"Delta (Put - how much put price falls per $1 increase in stock price):  {delta_put:.4f}")
print(f"Gamma - rate of change of delta:        {gamma:.6f}")
print(f"Vega (by 1 percent change in volatility):         {vega1pct:.4f}")
print(f"Theta (Call - loss per year): {theta_call:.4f}")
print(f"Theta (Put - loss per year):  {theta_put:.4f}")
print(f"Rho (Call - sensitivity to interest rates):   {rho_call:.4f}")
print(f"Rho (Put - sensitivity to interest rates):    {rho_put:.4f}")