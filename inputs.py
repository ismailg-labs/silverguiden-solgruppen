from converter import coins,convert
import math

def coin_input(form_data):
    results= None   #List with results
    error= None
    input_amount=None   #Amount of coins the user applies
    input_denomination= None  #Value user choose

    raw_amount= form_data.get("amount", "").strip().replace(",",".")  #Get text from "amount"
    from_coin= form_data.get("from_coin") #Get drop-down menu the user choosed

    if from_coin not in coins:
        error= "Invalid input, please choose a valid coin"
        return results, error, input_amount, input_denomination
    
    try:
        amount= float(raw_amount)

        if not math.isfinite(amount) :
            error= "Invalid input, amount must be a number"
        elif amount < 0:
            error= "Invalid input, amount can not be under 0"
        else:
            results=[]
            for target_coin in coins:
                value= convert(amount, from_coin, target_coin)
                value= int(value) if value.is_integer() else round(value,2)
                results.append((target_coin,value))               


            input_amount = int(amount) if amount.is_integer() else amount
            input_denomination= from_coin

    except ValueError:
        error= "Invalid input, amount can not be under 0"

    return results,error,input_amount,input_denomination

