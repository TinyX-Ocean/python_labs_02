from abc import ABC, abstractmethod

class Displayable(ABC):
    """接口：一个可以显示为字符串的对象"""
    @abstractmethod
    def get_info(self) -> str:
        """返回有关对象的简要信息"""
        pass

class PriceCalculable(ABC):
    """接口：一个可以计算最终价格的对象"""
    @abstractmethod
    def get_final_price(self) -> float:
        """返回考虑所有因素后的最终价格"""
        pass