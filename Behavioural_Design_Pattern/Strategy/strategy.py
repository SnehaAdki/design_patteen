class Printer:
    def __init__(self , format_strategy):
        self.format_strategy = format_strategy

    def print_string(self, message : str):
        print(self.format_strategy(message))


def lowecase_formatter(msg):
    return msg.lower()

def upercase_formatter(msg):
    return msg.upper()

if __name__ == '__main__':
    input_sting = "Sneha_ADKI_Vijay_Husband"
    low_printer = Printer(lowecase_formatter)
    low_printer.print_string(input_sting)

    up_printer = Printer(upercase_formatter)
    up_printer.print_string(input_sting)

# sneadki@WKMZT5C07F18 Design_Pattern % python3 Behavioural_Design_Pattern/Strategy/strategy.py 
# sneha_adki_vijay_husband
# SNEHA_ADKI_VIJAY_HUSBAND