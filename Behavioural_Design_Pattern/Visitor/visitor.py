from __future__ import annotations
from abc import ABC , abstractmethod

class ReportElement(ABC):
    def accept(self, visitor : ReportVisitor):
        visitor.visit(self)

class FixedPriceContract(ReportElement):
    def __init__(self ,price_per_year : int):
        self.price_per_year = price_per_year

class TimeAndMaterialContract(ReportElement):
    def __init__(self ,cost_per_hour : int , hours : int):
        self.cost_per_hour = cost_per_hour
        self.hours = hours

class SupportContract(ReportElement):
    def __init__(self , cost_per_mont : int):
        self.cost_per_mont = cost_per_mont

class ReportVisitor(ABC):
    @abstractmethod
    def visit_fpc(self, contract : FixedPriceContract):
        pass

    @abstractmethod
    def visit_tmc(self, contract : TimeAndMaterialContract):
        pass

    @abstractmethod
    def visit_sc(self, contract : SupportContract):
        pass

class MontlyCostReport(ReportVisitor):
    def visit_fpc(self, contract : FixedPriceContract):
        return contract.price_per_year / 12

    def visit_tmc(self, contract : TimeAndMaterialContract):
        return contract.cost_per_hour * contract.hours

    def visit_sc(self, contract : SupportContract):
        return contract.cost_per_mont

class YearlyCostReport(ReportVisitor):
    def visit_fpc(self, contract : FixedPriceContract):
        return contract.price_per_year

    def visit_tmc(self, contract : TimeAndMaterialContract):
        return contract.cost_per_hour * contract.hours 

    def visit_sc(self, contract : SupportContract):
        return contract.cost_per_mont * 12

if __name__ == '__main__':
    project_alpha = FixedPriceContract(10000)
    project_beta = TimeAndMaterialContract(150, 10)
    project_gamma = SupportContract(500)

    mc = MontlyCostReport()
    monthly_cost = mc.visit_fpc(project_alpha)
    monthly_cost +=mc.visit_tmc(project_beta)
    monthly_cost +=mc.visit_sc(project_gamma)
    print(f"Monly Cost is {monthly_cost}")

    yc = YearlyCostReport()
    yearly_cost = yc.visit_fpc(project_alpha)
    yearly_cost += yc.visit_tmc(project_beta)
    yearly_cost += yc.visit_sc(project_gamma)
    print(f"Yearly Visitor is {yearly_cost}")

# sneadki@WKMZT5C07F18 Design_Pattern % python3 Behavioural_Design_Pattern/Visitor/visitor.py
# Monly Cost is 2833.3333333333335
# Yearly Visitor is 17500