class Inventory:
    def __init__(self):
        self.items= {}


    def add_stocks_inventory(self, product):
        if product.product_id in self.items:
            product = self.items[product.product_id] 
            product.quantity += product.quantity
        else:
            self.items[product.product_id] = product


    def remove_stock_inventory(self, id, quantity):
        product = self.items[id] 
        product.quantity -= quantity

    
    def item_available(self, product_id, quantity):
        if product_id not in self.items:
            return False
        product = self.items[product_id]
        return product.quantity > quantity
    
    def get_item_by_id(self, product_id):
        return self.items[product_id]