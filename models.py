from datetime import datetime
from enum import Enum
from dataclasses import dataclass
from typing import Optional, List
import uuid

class OrderType(Enum):
    MARKET = "市價單"
    LIMIT = "限價單"

class OrderSide(Enum):
    BUY = "買入"
    SELL = "賣出"

class OrderStatus(Enum):
    PENDING = "待成交"
    PARTIAL_FILLED = "部分成交"
    FILLED = "已成交"
    CANCELLED = "已取消"
    REJECTED = "已拒絕"

@dataclass
class Stock:
    symbol: str
    name: str
    price: float
    volume: int
    last_updated: datetime
    
@dataclass
class User:
    user_id: str
    username: str
    balance: float
    created_at: datetime
    
@dataclass
class Position:
    user_id: str
    symbol: str
    quantity: int
    avg_price: float
    
@dataclass
class Order:
    order_id: str
    user_id: str
    symbol: str
    side: OrderSide
    order_type: OrderType
    quantity: int
    price: Optional[float]
    filled_quantity: int
    status: OrderStatus
    created_at: datetime
    updated_at: datetime
    
    def __post_init__(self):
        if not self.order_id:
            self.order_id = str(uuid.uuid4())
        if not self.created_at:
            self.created_at = datetime.now()
        if not self.updated_at:
            self.updated_at = datetime.now()
            
@dataclass
class Trade:
    trade_id: str
    buy_order_id: str
    sell_order_id: str
    symbol: str
    quantity: int
    price: float
    timestamp: datetime
    buyer_id: str
    seller_id: str
    
    def __post_init__(self):
        if not self.trade_id:
            self.trade_id = str(uuid.uuid4())
        if not self.timestamp:
            self.timestamp = datetime.now()

@dataclass
class MarketData:
    symbol: str
    price: float
    volume: int
    bid_price: float
    ask_price: float
    bid_size: int
    ask_size: int
    timestamp: datetime