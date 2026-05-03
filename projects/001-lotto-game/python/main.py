from bill_generator.controller import Controller
from bill_generator.extraction import Extraction
from bill_generator.winning_bill import WinningBill
from bill_generator.billGenerator import BillGenerator
from bill_generator.bill import Bill

if __name__ == "__main__":
    bill_generator = BillGenerator()
    extraction = Extraction()
    winning_bill = WinningBill(Bill,extraction)
    controller = Controller(bill_generator, extraction, winning_bill)

    controller.run()


