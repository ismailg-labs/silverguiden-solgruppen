import math

from converter import coins, convert


def coin_input(form_data):
    results= None   #List with results
    error= None
    input_amount=None   #Amount of coins the user applies
    input_denomination= None  #Value user choose

    raw_amount= form_data.get("amount", "").strip().replace(",",".")  #Get text from "amount"
    from_coin= form_data.get("from_coin") #Get drop-down menu the user choosed

    raw_amount_2 = form_data.get("amount_2", "").strip().replace(",",".")
    from_coin_2 = form_data.get("from_coin_2")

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
            total_penningar = convert(amount, from_coin, "Penning")

            if raw_amount_2:
                amount_2 = float(raw_amount_2)
                if not math.isfinite(amount_2) or amount_2 < 0:
                    raise ValueError("Invalid second amount")

                second_penningar = convert(amount_2, from_coin_2, "Penning")
                total_penningar += second_penningar
            
            results=[]
            for target_coin in coins:
                value= convert(total_penningar, "Penning", target_coin)
                value = int(value) if value.is_integer() else value
                results.append((target_coin,value))


            input_amount = int(amount) if amount.is_integer() else amount
            input_denomination= from_coin

    except ValueError:
        error = "Invalid input, amount must be a number"

    return results,error,input_amount,input_denomination

def show_panel(value, text):
    text= (text or ""). strip()

    if text== "":
        return 0; None

    try:
        amount = int(text)
    except ValueError:
        return 0, f"{value}:"

    if amount <0:
        return 0, f"{value}: Value can not be nagative"

    return amount, None

def read_inputs(formular):
    values= []
    error=[]

#Read formular
# Return values and error
    for value in total_values:
        amount, error_message= read( value, formular.get(value))
        if error_message:
            error.append(error_message)

        elif amount > 0 :
            values.append((amount, value))

# if empty
    if not error and not values:
        error.append("Select at least one coin")

        return values, error
