from converter import coins,convert


def coin_input(form_date):
    results= None
    error= None
    input_amount=None
    input_denomination= None

    raw_amount= form_data.get("amount", "").strip().replace(",",".")
    from_coin= form_data.get("denomination")

    try:
        amount= float(raw_amount)
        if amount < 0 :
            error= "Invalid input, amount can not be under 0"

        else:
            results={}
            for target_coin in coins.keys():
                value= convert(amount, from_coin, target_coin)
                results[target_coin]= int (value) if value.is_integer() else round(value,2)

            input_amount = int(amount) if amount.is_integer() else amount
            input_denomination= from_coin

    except ValueError:
        error= "Invalid input, amount can not be under 0"

    return results,error,input_amount,input_denomination

