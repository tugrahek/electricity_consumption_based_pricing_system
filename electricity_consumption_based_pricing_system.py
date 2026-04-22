ect_rate_for_industry = 0.01
ect_rate = 0.05
vat_rate_for_residential_and_agricultural = 0.1
vat_rate = 0.2
industry_single = 305.3828
industry_daytime = 309.1833
industry_peak = 490.9037
industry_night = 162.5171
industry_distribution = 64.7998
pps_single_low = 191.2220
pps_single_high = 282.8414
pps_daytime = 285.8616
pps_peak = 458.8843
pps_night = 148.1941
pps_distribution = 87.8175
residential_single_low = 48.2187
residential_single_high = .2271
residential_daytime = 115.7700
residential_peak = 208.3645
residential_night = 41.7225
residential_distribution = 85.8883
residential_special = 6.1590
residential_special_distribution = 58.2521
agricultural_single = 165.3096
agricultural_daytime = 170.4822
agricultural_peak = 280.0325
agricultural_night = 77.1882
agricultural_distribution = 72.1579
lighting_single = 259.5835
lighting_distribution = 84.1099
consumer_no = -1
consumer_count = 0
is_right = True
are_more_consumers = True
total_consumption_industry = 0
total_consumption_pps = 0
total_consumption_pps_single = 0
total_consumption_pps_multi = 0
total_consumption_residential = 0
total_consumption_agricultural = 0
total_consumption_lighting = 0
industry_over_consumption_count = 0
residential_highest_consumption_per_day= 0
other_highest_consumption_per_day=0
# For knowing the number of consumer in each type:

# CONSTANT BÜYÜK

# FIRST PART:
while are_more_consumers:
    # We are taking the consumer no
    consumer_no = int(input("Consumer no(0 indicates that there are no more consumers): "))
    while consumer_no < 0:
        print("Consumer number must be greater than 0")
        consumer_no = int(input("Consumer no(0 indicates that there are no more consumers): "))
    if consumer_no == 0:
        are_more_consumers = False
        print("Done")
        break
    else:
        consumer_count += 1
    is_right = True
    # We are taking the consumer type
    consumer_type = input("Consumer type(I/i/P/p/A/a/R/r/L/l) : ")
    while consumer_type not in ["I", "i", "P", "p", "A", "a", "R", "r", "L", "l"]:
        print("Please enter a correct letter ")
        consumer_type = input("Consumer type(I/i/P/p/A/a/R/r/L/l) : ")
    # We are looking if its R or not because we wanna know if its special
    if consumer_type in ["R", "r"]:
        is_residential_special = input("Is the family of a martyrs or veteran?(Y/y/N/n): ")
        while is_residential_special not in ["N", "n", "Y", "y"]:
            print("Please enter a correct letter ")
            is_residential_special = input("Is the family of a martyrs or veteran?(Y/y/N/n): ")
        if is_residential_special in ["Y", "y"]:
            single_or_multi = ["S","s"]
        else:
            single_or_multi = input("Single-Time/Multi-Time(S/s/M/m)?: ")
            while single_or_multi not in ["S", "s", "M", "m"]:
                print("Please enter S/s/M/m")
                single_or_multi = input("Single-Time/Multi-Time(S/s/M/m)?: ")

    # When consumer type is not R or L,we are asking if its Single or Multi
    if consumer_type in ["I", "i", "P", "p", "A", "a"]:
        single_or_multi = input("Single-Time/Multi-Time(S/s/M/m)?: ")
        while single_or_multi not in ["S", "s", "M", "m"]:
            print("Please enter S/s/M/m")
            single_or_multi = input("Single-Time/Multi-Time(S/s/M/m)?: ")
            # if consumer_type in ["I","i"]:
            #   industry_consumer_count += 1
            # elif consumer_type in ["P","p"]:
            #   pps_consumer_count += 1
            # elif consumer_type in ["R","r"]:
            #  residential_consumer_count += 1
            # elif consumer_type in ["A","a"]:
            #   agricultural_consumer_count += 1
            # elif consumer_type in ["L", "l"]:
            #   lighting_consumer_count += 1

    # These are the questions we are asking to the users

    previous_daytime = int(input("Previous daytime period meter value: "))
    while previous_daytime < 0:
        print("The value must be greater than or equal to zero")
        previous_daytime = int(input("Previous daytime period meter value: "))
    current_daytime = int(input("Current daytime period meter value: "))
    while current_daytime < previous_daytime:
        print("Current daytime must be equal or bigger than previous daytime")
        current_daytime = int(input("Current daytime period meter value: "))
    previous_peak = int(input("Previous peak period meter value: "))
    while previous_peak < 0:
        print("The value must be greater than or equal to zero")
        previous_peak = int(input("Previous peak period meter value: "))
    current_peak = int(input("Current peak period meter value: "))
    while current_peak < previous_peak:
        print("Current peak must be equal or bigger than previous peak")
        current_peak = int(input("Current peak period meter value: "))
    previous_night = int(input("Previous night period meter value: "))
    while previous_night < 0:
        print("The value must be greater than or equal to zero")
        previous_night = int(input("Previous night period meter value: "))
    current_night = int(input("Current night period meter value: "))
    while current_night < previous_night:
        print("Current night must be equal or bigger than previous night")
        current_night = int(input("Current night period meter value: "))
    number_of_days_between = int(input("Number of days between previous and current meter reading: "))
    while number_of_days_between <= 0:
        print("Number of days between previous and current meter reading must be bigger than 0")
        number_of_days_between = int(input("Number of days between previous and current meter reading: "))
    total_electricity_consumption_in_year = int(
        input("The total amount of electricity consumption in the current year until this period: "))
    while total_electricity_consumption_in_year < 0:
        print("Your value must be greater or equal to 0")
        total_electricity_consumption_in_year = int(
            input("The total amount of electricity consumption in the current year until this period: "))

    # SECOND PART:Operations

    # General operations
    daytime_period = current_daytime - previous_daytime
    peak_period = current_peak - previous_peak
    night_period = current_night - previous_night
    total_electricity_consumption_in_period = daytime_period + peak_period + night_period
    low_or_high = total_electricity_consumption_in_period / number_of_days_between

    # Operations for industry single
    industry_single_electricity_fee = total_electricity_consumption_in_period * industry_single
    industry_single_ect_fee = industry_single_electricity_fee * ect_rate_for_industry
    # industry distribution fee
    industry_distribution_fee = total_electricity_consumption_in_period * industry_distribution
    # the rest of single fee operations
    industry_single_vat_fee = (industry_single_electricity_fee + industry_single_ect_fee + industry_distribution_fee) * vat_rate
    industry_single_total_fee = industry_single_electricity_fee + industry_single_ect_fee + industry_distribution_fee + industry_single_vat_fee

    # Operations for industry Multi
    industry_daytime_electricity_fee = daytime_period * industry_daytime
    industry_peak_electricity_fee = peak_period * industry_peak
    industry_night_electricity_fee = night_period * industry_night
    industry_multi_electricity_fee = industry_daytime_electricity_fee + industry_peak_electricity_fee + industry_night_electricity_fee
    industry_multi_ect_fee = industry_multi_electricity_fee * ect_rate_for_industry
    industry_multi_vat_fee = (industry_multi_electricity_fee + industry_multi_ect_fee + industry_distribution_fee) * vat_rate
    industry_multi_total_fee = industry_multi_electricity_fee + industry_multi_ect_fee + industry_distribution_fee + industry_multi_vat_fee

    # Operations for pps single:
    # When its low
    pps_single_low_electricity_fee = total_electricity_consumption_in_period * pps_single_low
    pps_single_low_ect_fee = pps_single_low_electricity_fee * ect_rate
    # pps distribution fee
    pps_distribution_fee = total_electricity_consumption_in_period * pps_distribution
    pps_single_low_vat_fee = (pps_single_low_electricity_fee + pps_single_low_ect_fee + pps_distribution_fee) * vat_rate
    pps_single_low_total_fee = pps_single_low_electricity_fee + pps_single_low_ect_fee + pps_distribution_fee + pps_single_low_vat_fee
    # When its high
    pps_single_high_electricity_fee = total_electricity_consumption_in_period * pps_single_high
    pps_single_high_ect_fee = pps_single_high_electricity_fee * ect_rate
    pps_single_high_vat_fee = ( pps_single_high_electricity_fee + pps_single_high_ect_fee + pps_distribution_fee) * vat_rate
    pps_single_high_total_fee = pps_single_high_electricity_fee + pps_single_high_ect_fee + pps_distribution_fee + pps_single_high_vat_fee

    # Operations for pps multi:
    pps_daytime_electricity_fee = daytime_period * pps_daytime
    pps_peak_electricity_fee = peak_period * pps_peak
    pps_night_electricity_fee = night_period * pps_night
    pps_multi_electricity_fee = pps_daytime_electricity_fee + pps_peak_electricity_fee + pps_night_electricity_fee
    pps_multi_ect_fee = pps_multi_electricity_fee * ect_rate
    pps_multi_vat_fee = (pps_multi_electricity_fee + pps_multi_ect_fee + pps_distribution_fee) * vat_rate
    pps_multi_total_fee = pps_multi_electricity_fee + pps_multi_ect_fee + pps_distribution_fee + pps_multi_vat_fee

    # Operations for residential single:
    # When its low
    residential_single_low_electricity_fee = total_electricity_consumption_in_period * residential_single_low
    residential_single_low_ect_fee = residential_single_low_electricity_fee * ect_rate
    # pps distribution fee
    residential_distribution_fee = total_electricity_consumption_in_period * residential_distribution
    residential_single_low_vat_fee = ( residential_single_low_electricity_fee + residential_single_low_ect_fee + residential_distribution_fee) * vat_rate_for_residential_and_agricultural
    residential_single_low_total_fee = residential_single_low_electricity_fee + residential_single_low_ect_fee + residential_distribution_fee + residential_single_low_vat_fee
    # When its high
    residential_single_high_electricity_fee = total_electricity_consumption_in_period * residential_single_high
    residential_single_high_ect_fee = residential_single_high_electricity_fee * ect_rate
    residential_single_high_vat_fee = ( residential_single_high_electricity_fee + residential_single_high_ect_fee + residential_distribution_fee) * vat_rate_for_residential_and_agricultural
    residential_single_high_total_fee = residential_single_high_electricity_fee + residential_single_high_ect_fee + residential_distribution_fee + residential_single_high_vat_fee

    # Operations for residential multi:
    residential_daytime_electricity_fee = daytime_period * residential_daytime
    residential_peak_electricity_fee = peak_period * residential_peak
    residential_night_electricity_fee = night_period * residential_night
    residential_multi_electricity_fee = residential_daytime_electricity_fee + residential_peak_electricity_fee + residential_night_electricity_fee
    residential_multi_ect_fee = residential_multi_electricity_fee * ect_rate
    residential_multi_vat_fee = (residential_multi_electricity_fee + residential_multi_ect_fee + residential_distribution_fee) * vat_rate_for_residential_and_agricultural
    residential_multi_total_fee = residential_multi_electricity_fee + residential_multi_ect_fee + residential_distribution_fee + residential_multi_vat_fee

    # Operations for residential special:
    residential_special_electricity_fee = total_electricity_consumption_in_period * residential_special
    residential_special_ect_fee = residential_special_electricity_fee * ect_rate
    # residential special distribution fee
    residential_special_distribution_fee = total_electricity_consumption_in_period * residential_special_distribution
    # the rest of single fee operations
    residential_special_vat_fee = ( residential_special_electricity_fee + residential_special_ect_fee + residential_special_distribution_fee) * vat_rate_for_residential_and_agricultural
    residential_special_total_fee = residential_special_electricity_fee + residential_special_ect_fee + residential_special_distribution_fee + residential_special_vat_fee

    # Operations for agricultural single:
    agricultural_single_electricity_fee = total_electricity_consumption_in_period * agricultural_single
    agricultural_single_ect_fee = agricultural_single_electricity_fee * ect_rate
    # agricultural distribution fee
    agricultural_distribution_fee = total_electricity_consumption_in_period * agricultural_distribution
    # the rest of single fee operations
    agricultural_single_vat_fee = ( agricultural_single_electricity_fee + agricultural_single_ect_fee + agricultural_distribution_fee) * vat_rate_for_residential_and_agricultural
    agricultural_single_total_fee = agricultural_single_electricity_fee + agricultural_single_ect_fee + agricultural_distribution_fee + agricultural_single_vat_fee

    # Operations for agricultural multi:
    agricultural_daytime_electricity_fee = daytime_period * agricultural_daytime
    agricultural_peak_electricity_fee = peak_period * agricultural_peak
    agricultural_night_electricity_fee = night_period * agricultural_night
    agricultural_multi_electricity_fee = agricultural_daytime_electricity_fee + agricultural_peak_electricity_fee + agricultural_night_electricity_fee
    agricultural_multi_ect_fee = agricultural_multi_electricity_fee * ect_rate
    agricultural_multi_vat_fee = (agricultural_multi_electricity_fee + agricultural_multi_ect_fee + agricultural_distribution_fee) * vat_rate_for_residential_and_agricultural
    agricultural_multi_total_fee = agricultural_multi_electricity_fee + agricultural_multi_ect_fee + agricultural_distribution_fee + agricultural_multi_vat_fee

    # Operations for lightining(single):
    lighting_single_electricity_fee = total_electricity_consumption_in_period * lighting_single
    lighting_single_ect_fee = lighting_single_electricity_fee * ect_rate
    # lighting distribution fee
    lighting_distribution_fee = total_electricity_consumption_in_period * lighting_distribution
    # the rest of single fee operations
    lighting_single_vat_fee = (lighting_single_electricity_fee + lighting_single_ect_fee + lighting_distribution_fee) * vat_rate
    lighting_single_total_fee = lighting_single_electricity_fee + lighting_single_ect_fee + lighting_distribution_fee + lighting_single_vat_fee

# Prints for each consumer:

    print(f"Consumer no: {consumer_no}")
    if consumer_type in ["I", "i"]:
        print(f"Consumer type: Industry")
    if consumer_type in ["P", "p"]:
        print(f"Consumer type: Public and Private Services Sector and Other")
    if consumer_type in ["R", "r"]:
        print(f"Consumer type: Residtenial")
    if consumer_type in ["A", "a"]:
        print(f"Consumer type: Agricultural")
    if consumer_type in ["L", "l"]:
        print(f"Consumer type: Lighting")
    print(f"Daytime period electricity consumption amount in this period is {daytime_period} kWh.")
    print(f"Peak period elecriticty consumption amount in this period is {peak_period} kWh.")
    print(f"Night period electricity consumption amount in this period is {night_period} kWh.")
    print(f"Total electricity consumption in this period is {total_electricity_consumption_in_period} kWh.")

# Prints for industry type consumer:
    industry_consumer_count = 0
    if consumer_type in ["I", "i"] and single_or_multi in ["s", "S"]:
        print(f"Total electricity consumption fee in this period is {industry_single_electricity_fee / 100:.2f} TL.")
        print(f"ECT amount to be transferred to the municipality this period is {industry_single_ect_fee / 100:.2f} TL.")
        print(f"VAT amount to be transferred to the state this period is {industry_single_vat_fee / 100:.2f} TL.")
        print(f"Total invoice amount for this period is {industry_single_total_fee / 100:.2f} TL.")

        profit_loss_for_industry_single = industry_single_total_fee - industry_multi_total_fee
        if profit_loss_for_industry_single > 0:
            print(f"Your profit amount is {profit_loss_for_industry_single / 100:.2f} TL.")
        elif profit_loss_for_industry_single < 0:
            print(f"Your loss amount is {profit_loss_for_industry_single / -100:.2f} TL.")
        else:
            print("There is no profit or loss.")
        if total_electricity_consumption_in_year >= 1000:
            print("You deserve to be a Eligible/Free consumer.")
        industry_consumer_count += 1

    if consumer_type in ["I", "i"] and single_or_multi in ["M", "m"]:
        print(f"Total electricity consumption fee in this period is {industry_multi_electricity_fee / 100:.2f} TL.")
        print(f"ECT amount to be transferred to the municipality this period is {industry_multi_ect_fee / 100:.2f} TL.")
        print(f"VAT amount to be transferred to the state this period is {industry_multi_vat_fee / 100:.2f} TL.")
        print(f"Total invoice amount for this period is {industry_multi_total_fee / 100:.2f} TL.")
        profit_loss_for_industry_multi =  industry_multi_total_fee - industry_single_total_fee
        if profit_loss_for_industry_multi > 0:
            print(f"Your profit amount is {profit_loss_for_industry_multi / 100:.2f} TL.")
        elif profit_loss_for_industry_multi < 0:
            print(f"Your loss amount is {profit_loss_for_industry_multi / -100:.2f} TL.")
        else:
            print("There is no profit or loss.")
        if total_electricity_consumption_in_year >= 1000:
            print("You deserve to be a Eligible/Free consumer.")
        industry_consumer_count += 1

    if consumer_type in ["i", "I"]:
        if total_consumption_industry > 10000 or industry_single_total_fee > 100000 or industry_multi_total_fee > 100000:
            industry_over_consumption_count += 1

#Prints for PPS type consumers:
    pps_consumer_count = 0
    pps_single_count = 0
    if consumer_type in ["P", "p"] and single_or_multi in ["s", "S"]:
        if low_or_high <= 30:
            print(f"Total electricity consumption fee in this period is {pps_single_low_electricity_fee / 100:.2f} TL.")
            print(f"ECT amount to be transferred to the municipality this period is {pps_single_low_ect_fee / 100:.2f} TL.")
            print(f"VAT amount to be transferred to the state this period is {pps_single_low_vat_fee / 100:.2f} TL.")
            print(f"Total invoice amount for this period is {pps_single_low_total_fee / 100:.2f} TL.")
            profit_loss_for_pps_single_low = - pps_single_low_total_fee - pps_multi_total_fee
            if profit_loss_for_pps_single_low > 0:
                print(f"Your profit amount is {profit_loss_for_pps_single_low / 100:.2f} TL.")
            elif profit_loss_for_pps_single_low < 0:
                print(f"Your loss amount is {profit_loss_for_pps_single_low / -100:.2f} TL.")
            else:
                print("There is no profit or loss.")
            if total_electricity_consumption_in_year >= 1000:
                print("You deserve to be a Eligible/Free consumer.")
                pps_consumer_count += 1
                pps_single_count += 1
        else:
            print(f"Total electricity consumption fee in this period is {pps_single_high_electricity_fee / 100:.2f} TL.")
            print(f"ECT amount to be transferred to the municipality this period is {pps_single_high_ect_fee / 100:.2f} TL.")
            print(f"VAT amount to be transferred to the state this period is {pps_single_high_vat_fee / 100:.2f} TL.")
            print(f"Total invoice amount for this period is {pps_single_high_total_fee / 100:.2f} TL.")
            profit_loss_for_pps_single_high = pps_single_high_total_fee - pps_multi_total_fee
            if profit_loss_for_pps_single_high > 0:
                print(f"Your profit amount is {profit_loss_for_pps_single_high / 100:.2f} TL.")
            elif profit_loss_for_pps_single_high < 0:
                print(f"Your loss amount is {profit_loss_for_pps_single_high / -100:.2f} TL.")
            else:
                print("There is no profit or loss.")
            if total_electricity_consumption_in_year >= 1000:
                print("You deserve to be a Eligible/Free consumer.")
            pps_consumer_count += 1

    pps_multi_count = 0
    if consumer_type in ["P", "p"] and single_or_multi in ["M", "m"]:
        print(f"Total electricity consumption fee in this period is {pps_multi_electricity_fee / 100:.2f} TL.")
        print(f"ECT amount to be transferred to the municipality this period is {pps_multi_ect_fee / 100:.2f} TL.")
        print(f"VAT amount to be transferred to the state this period is {pps_multi_vat_fee / 100:.2f} TL.")
        print(f"Total invoice amount for this period is {pps_multi_total_fee / 100:.2f} TL.")
        if low_or_high <= 30:
            profit_loss_for_pps_multi = pps_multi_total_fee - pps_single_low_total_fee
        else:
            profit_loss_for_pps_multi = pps_multi_total_fee  - pps_single_high_total_fee
        if profit_loss_for_pps_multi > 0:
            print(f"Your profit amount is {profit_loss_for_pps_multi / 100:.2f} TL.")
        elif profit_loss_for_pps_multi < 0:
            print(f"Your loss amount is {profit_loss_for_pps_multi / -100:.2f} TL.")
        else:
            print("There is no profit or loss.")
        if total_electricity_consumption_in_year >= 1000:
            print("You deserve to be a Eligible/Free consumer.")
        pps_consumer_count += 1
        pps_multi_count += 1

# Prints for residential type consumer:
    residential_consumer_count = 0
    if consumer_type in ["R", "r"] and single_or_multi in ["s", "S"]:
        if low_or_high <= 8:
            print(f"Total electricity consumption fee in this period is {residential_single_low_electricity_fee / 100:.2f} TL.")
            print(f"ECT amount to be transferred to the municipality this period is {residential_single_low_ect_fee / 100:.2f} TL.")
            print(f"VAT amount to be transferred to the state this period is {residential_single_low_vat_fee / 100:.2f} TL.")
            print(f"Total invoice amount for this period is {residential_single_low_total_fee / 100:.2f} TL.")
            profit_loss_for_residential_single_low = residential_single_low_total_fee - residential_multi_total_fee
            if profit_loss_for_residential_single_low > 0:
                print(f"Your profit amount is {profit_loss_for_residential_single_low / 100:.2f} TL.")
            elif profit_loss_for_pps_single_low < 0:
                print(f"Your loss amount is {profit_loss_for_residential_single_low / -100:.2f} TL.")
            else:
                print("There is no profit or loss.")
            if total_electricity_consumption_in_year >= 1000:
                print("You deserve to be a Eligible/Free consumer.")
            residential_consumer_count += 1
        else:
            print(f"Total electricity consumption fee in this period is {residential_single_high_electricity_fee / 100:.2f} TL.")
            print(f"ECT amount to be transferred to the municipality this period is {residential_single_high_ect_fee / 100:.2f} TL.")
            print(f"VAT amount to be transferred to the state this period is {residential_single_high_vat_fee / 100:.2f} TL.")
            print(f"Total invoice amount for this period is {residential_single_high_total_fee / 100:.2f} TL.")
            profit_loss_for_residential_single_high = residential_single_high_total_fee -residential_multi_total_fee
            if profit_loss_for_residential_single_high > 0:
                print(f"Your profit amount is {profit_loss_for_residential_single_high / 100:.2f} TL.")
            elif profit_loss_for_pps_single_high < 0:
                print(f"Your loss amount is {profit_loss_for_residential_single_high / -100:.2f} TL.")
            else:
                print("There is no profit or loss.")
            if total_electricity_consumption_in_year >= 1000:
                print("You deserve to be a Eligible/Free consumer.")
            residential_consumer_count += 1

    if consumer_type in ["R", "r"] and is_residential_special in ["y", "Y"]:
        print(f"Total electricity consumption fee in this period is {residential_special_electricity_fee / 100:.2f} TL.")
        print(f"ECT amount to be transferred to the municipality this period is {residential_special_ect_fee / 100:.2f} TL.")
        print(f"VAT amount to be transferred to the state this period is {residential_special_vat_fee / 100:.2f} TL.")
        print(f"Total invoice amount for this period is {residential_special_total_fee / 100:.2f} TL.")
        if total_electricity_consumption_in_year >= 1000:
            print("You deserve to be a Eligible/Free consumer.")
        residential_consumer_count += 1

    if consumer_type in ["R", "r"] and single_or_multi in ["m", "M"]:
        print(f"Total electricity consumption fee in this period is {residential_multi_electricity_fee / 100:.2f} TL.")
        print(f"ECT amount to be transferred to the municipality this period is {residential_multi_ect_fee / 100:.2f} TL.")
        print(f"VAT amount to be transferred to the state this period is {residential_multi_vat_fee / 100:.2f} TL.")
        print(f"Total invoice amount for this period is {residential_multi_total_fee / 100:.2f} TL.")
        if low_or_high <= 30:
            profit_loss_for_residential_multi = residential_multi_total_fee - residential_single_low_total_fee
        else:
            profit_loss_for_residential_multi = residential_multi_total_fee - residential_single_high_total_fee
        if profit_loss_for_residential_multi > 0:
            print(f"Your profit amount is {profit_loss_for_residential_multi / 100:.2f} TL.")
        elif profit_loss_for_residential_multi < 0:
            print(f"Your loss amount is {profit_loss_for_residential_multi / -100:.2f} TL.")
        else:
            print("There is no profit or loss.")
        if total_electricity_consumption_in_year >= 1000:
            print("You deserve to be a Eligible/Free consumer.")
        residential_consumer_count += 1

# Prints for agricultural type consumer:
    agricultural_consumer_count = 0
    if consumer_type in ["a", "A"] and single_or_multi in ["s", "S"]:
        print(f"Total electricity consumption fee in this period is {agricultural_single_electricity_fee / 100:.2f} TL.")
        print(f"ECT amount to be transferred to the municipality this period is {agricultural_single_ect_fee / 100:.2f} TL.")
        print(f"VAT amount to be transferred to the state this period is {agricultural_single_vat_fee / 100:.2f} TL.")
        print(f"Total invoice amount for this period is {agricultural_single_total_fee / 100 :.2f} TL.")
        profit_loss_for_agricultural_single = agricultural_single_total_fee - agricultural_multi_total_fee
        if profit_loss_for_agricultural_single > 0:
            print(f"Your profit amount is {profit_loss_for_agricultural_single / 100:.2f} TL.")
        elif profit_loss_for_agricultural_single < 0:
            print(f"Your loss amount is {profit_loss_for_agricultural_single / -100:.2f} TL.")
        else:
            print("There is no profit or loss.")
        if total_electricity_consumption_in_year >= 1000:
            print("You deserve to be a Eligible/Free consumer.")
        agricultural_consumer_count += 1

    if consumer_type in ["a", "A"] and single_or_multi in ["m", "M"]:
        print(f"Total electricity consumption fee in this period is {agricultural_multi_electricity_fee / 100:.2f} TL.")
        print(f"ECT amount to be transferred to the municipality this period is {agricultural_multi_ect_fee / 100:.2f} TL.")
        print(f"VAT amount to be transferred to the state this period is {agricultural_multi_vat_fee / 100:.2f} TL.")
        print(f"Total invoice amount for this period is {agricultural_multi_total_fee / 100:.2f} TL.")
        profit_loss_for_agricultural_multi = agricultural_multi_total_fee - agricultural_single_total_fee
        if profit_loss_for_agricultural_multi > 0:
            print(f"Your profit amount is {profit_loss_for_agricultural_multi / 100:.2f} TL.")
        elif profit_loss_for_industry_multi < 0:
            print(f"Your loss amount is {profit_loss_for_agricultural_multi / -100:.2f} TL.")
        else:
            print("There is no profit or loss.")
        if total_electricity_consumption_in_year >= 1000:
            print("You deserve to be a Eligible/Free consumer.")
        agricultural_consumer_count += 1
#Prints for Lighting type consumer:
    lighting_consumer_count = 0
    if consumer_type in ["l", "L"]:
        print(f"Total electricity consumption fee in this period is {lighting_single_electricity_fee / 100:.2f} TL.")
        print(
            f"ECT amount to be transferred to the municipality this period is {lighting_single_ect_fee / 100:.2f} TL.")
        print(f"VAT amount to be transferred to the state this period is {lighting_single_vat_fee / 100:.2f} TL.")
        print(f"Total invoice amount for this period is {lighting_single_total_fee / 100:.2f} TL.")
        if total_electricity_consumption_in_year >= 1000:
            print("You deserve to be a Eligible/Free consumer.")
        lighting_consumer_count += 1

#Finding total electric consumptions:
    if consumer_type in ["I", "i"]:
        total_consumption_industry += total_electricity_consumption_in_period
    if consumer_type in ["P", "p"]:
        total_consumption_pps += total_electricity_consumption_in_period
    if consumer_type in ["P", "p"] and single_or_multi in ["S", "s"]:
        total_consumption_pps_single += total_electricity_consumption_in_period
    if consumer_type in ["P", "p"] and single_or_multi in ["M", "m"]:
        total_consumption_pps_multi += total_electricity_consumption_in_period
    if consumer_type in ["R", "r"]:
        total_consumption_residential += total_electricity_consumption_in_period
    if consumer_type in ["A", "a"]:
        total_consumption_agricultural += total_electricity_consumption_in_period
    if consumer_type in ["L", "l"]:
        total_consumption_lighting += total_electricity_consumption_in_period
    bornova_total_electric_consumption = total_consumption_agricultural + total_consumption_industry + total_consumption_lighting + total_consumption_pps + total_consumption_residential

    average_electricity_consumption_per_day = total_electricity_consumption_in_period / number_of_days_between
    if consumer_type in ["R","r"] and residential_highest_consumption_per_day < average_electricity_consumption_per_day:
        residential_highest_consumption_per_day = average_electricity_consumption_per_day
        residential_highest_consumer_no = consumer_no
        if single_or_multi in ["M","m"]:
            residential_highest_consumptions_period_bill=  residential_multi_total_fee       
        elif single_or_multi in ["S","s"] and low_or_high <= 30:
            residential_highest_consumptions_period_bill= residential_single_low_total_fee
        elif single_or_multi in ["S","s"] and low_or_high > 30:
            residential_highest_consumptions_period_bill = residential_single_high_total_fee
        else:
            residential_highest_consumptions_period_bill = residential_special_total_fee
    elif consumer_type not in ["R","r"] and other_highest_consumption_per_day < average_electricity_consumption_per_day:
        other_highest_consumption_per_day = average_electricity_consumption_per_day
        if consumer_type in ["I", "i"]:
            other_highest_consumer_type=consumer_type
            other_highest_consumer_no = consumer_no
            if single_or_multi in ["S","s"]:
                other_highest_consumption_bill= industry_single_total_fee
            else:
                other_highest_consumption_bill = industry_multi_total_fee
                
        elif  consumer_type in ["P", "p"]:
            other_highest_consumer_type = consumer_type
            other_highest_consumer_no=consumer_no
            if single_or_multi in ["S","s"]:
                if low_or_high <= 30:
                    other_highest_consumption_bill = pps_single_low_total_fee
                else:
                    other_highest_consumption_bill = pps_single_high_total_fee
            else:
                other_highest_consumption_bill = pps_multi_total_fee
                          
        elif consumer_type in ["A", "a"]:
            other_highest_consumer_type = consumer_type
            other_highest_consumer_no = consumer_no
            if single_or_multi in ["S","s"]:
                other_highest_consumption_bill = agricultural_single_total_fee
            else:
                other_highest_consumption_bill = agricultural_multi_total_fee
                     
        elif consumer_type in ["L", "l"]:
            other_highest_consumer_type = consumer_type
            other_highest_consumer_no = consumer_no
            other_highest_consumption_bill = lighting_single_total_fee
        
        
        
    
            
        
    


print(f"There are {industry_consumer_count} consumers for industry.")
print(f"There are {industry_consumer_count * 100 / consumer_count} % consumers for industry.")
print(f"Total  electricity consumption in this period for industry is {total_consumption_industry} kWh.")
print(f"Average electricity consumption is for industry {total_consumption_industry / industry_consumer_count} kWh.")

print(f"{industry_over_consumption_count} industry type consumers whose electricity consumption amount is more than 10000 kWh or whose electricity bill is more than 100000 TL")
print(f"Their percentage is {industry_over_consumption_count * 100 / industry_consumer_count} % among industry type consumers.")

print(f"There are {pps_consumer_count} consumers for pps.")
print(f"There are {pps_consumer_count * 100 / consumer_count} % consumers for pps.")
print(f"Total  electricity consumption in this period for pps is {total_consumption_pps} kWh.")
print(f"Average electricity consumption is for pps {total_consumption_pps / pps_consumer_count} kWh.")
print(f"There are {pps_single_count} consumers who prefer single time tariff for pps.")
print(f"There are {pps_multi_count} consumers who prefer multi time tariff for pps.")
print(f"There are {pps_single_count * 100 / pps_consumer_count} % consumers for pps single.")
print(f"There are {pps_multi_count * 100 / pps_consumer_count} % consumers for pps multi.")
print(f"Average daily electricity consumption is {total_consumption_pps_single / number_of_days_between} kWh for pps single.")
print(f"Average daily electricity consumption is {total_consumption_pps_multi / number_of_days_between} kWh for pps multi.")

print(f"There are {residential_consumer_count} consumers for residential.")
print(f"There are {residential_consumer_count * 100 / consumer_count} % consumers for residential.")
print(f"Total  electricity consumption in this period for residential is {total_consumption_residential} kWh.")
print(f"Average electricity consumption is for residential {total_consumption_residential / residential_consumer_count} kWh.")
print(f"Highest daily average electricity consumption for residential consumers is {residential_highest_consumption_per_day:.2f} , {residential_highest_consumptions_period_bill} TL is the bill and residential no i:: {residential_highest_consumer_no}  ")

print(f"Highest daily average electricity consumption other than residential consumers is {other_highest_consumption_per_day}, the consumers type is {other_highest_consumer_type} the consumers bill for a period is {other_highest_consumption_bill} Tl and the consumers no is {other_highest_consumer_no}")


print(f"There are {agricultural_consumer_count} consumers for agricultural.")
print(f"There are {agricultural_consumer_count * 100 / consumer_count} % consumers for agricultural.")
print(f"Total  electricity consumption in this period for agricultural is {total_consumption_agricultural} kWh.")
print(f"Average electricity consumption is for agricultural {total_consumption_agricultural / agricultural_consumer_count} kWh.")

print(f"There are {lighting_consumer_count} consumers for lighting.")
print(f"There are {lighting_consumer_count * 100 / consumer_count} % consumers for lighting.")
print(f"Total  electricity consumption in this period for lighting is {total_consumption_lighting} kWh.")
print(f"Average electricity consumption is for lighting {total_consumption_lighting / lighting_consumer_count} kWh.")

print(f"Bornova's total electricity consumption is {bornova_total_electric_consumption} kWh.")
print(f"Total revenue amounts  obtained by the GDZ corporation is {industry_single_electricity_fee + industry_multi_electricity_fee + pps_single_low_electricity_fee + pps_single_high_electricity_fee + pps_multi_electricity_fee + agricultural_multi_electricity_fee + agricultural_single_electricity_fee + lighting_single_electricity_fee + residential_multi_electricity_fee + residential_single_high_electricity_fee + residential_single_low_electricity_fee + residential_special_electricity_fee / 100}TL. ")
print(f"Total revenue amounts  obtained by the munipilacity is {industry_single_ect_fee + industry_multi_ect_fee + pps_single_high_ect_fee + pps_single_low_ect_fee + pps_multi_ect_fee + agricultural_multi_ect_fee + agricultural_single_ect_fee + lighting_single_ect_fee + residential_multi_ect_fee + residential_single_low_ect_fee + residential_single_high_ect_fee + residential_special_ect_fee} TL.")
print(f"Total revenue amounts  obtained by the state is {industry_single_vat_fee + industry_multi_vat_fee + pps_single_high_vat_fee + pps_single_low_vat_fee + pps_multi_vat_fee + agricultural_multi_vat_fee + agricultural_single_vat_fee + lighting_single_vat_fee + residential_multi_vat_fee + residential_special_vat_fee + residential_single_low_vat_fee + residential_single_high_vat_fee} TL.")