import math

from converter import coins, convert, calculate_silver_weight


def coin_input(form_data):
    results= None   #List with results
    error= None
    input_amount=None   #Amount of coins the user applies
    input_denomination= None  #Value user choose
    silver_weight= None

    raw_amount= form_data.get("amount", "").strip().replace(",",".")  #Get text from "amount"
    from_coin= form_data.get("from_coin") #Get drop-down menu the user choosed

    raw_amount_2 = form_data.get("amount_2", "").strip().replace(",",".")
    from_coin_2 = form_data.get("from_coin_2")

    if from_coin not in coins:
        error= "Invalid input, please choose a valid coin"
        return results, error, input_amount, input_denomination,silver_weight
    
    try:
        amount= float(raw_amount)

        if not math.isfinite(amount) :
            error= "Invalid input, amount must be a number"
        elif amount < 0:
            error= "Invalid input, amount can not be under 0"
        else:
            total_penningar = convert(amount, from_coin, "Penning")

            if raw_amount_2:
                amount_2 = float(raw_amount_2)

                if from_coin_2 not in coins:
                    error = "Invalid input, please choose a valid coin"
                    return results, error, input_amount, input_denomination,silver_weight

                if not math.isfinite(amount_2):
                    error = "Invalid input, amount must be a number"
                    return results, error, input_amount, input_denomination,silver_weight

                if amount_2 < 0:
                    error = "Invalid input, amount can not be under 0"
                    return results, error, input_amount, input_denomination,silver_weight

                second_penningar = convert(amount_2, from_coin_2, "Penning")
                total_penningar += second_penningar

            if not math.isfinite(total_penningar):
                error = "Invalid input, amount is too large"
                return results, error, input_amount, input_denomination,silver_weight
            
            results=[]
            for target_coin in coins:
                value= convert(total_penningar, "Penning", target_coin)
                value = int(value) if value.is_integer() else value
                results.append((target_coin,value))


            silver_weight = calculate_silver_weight({"Penning": total_penningar})
            input_amount = int(amount) if amount.is_integer() else amount
            input_denomination= from_coin

    except ValueError:
        error = "Invalid input, amount must be a number"

    return results,error,input_amount,input_denomination,silver_weight
