from abc import ABC, abstractmethod

# Abstract Products
class Button(ABC): pass
class Checkbox(ABC): pass

# Concrete Products (Mac)
class MacButton(Button): pass
class MacCheckbox(Checkbox): pass

# Concrete Products (Windows)
class WinButton(Button): pass
class WinCheckbox(Checkbox): pass

# Abstract Factory
class GUIFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button: pass
    
    @abstractmethod
    def create_checkbox(self) -> Checkbox: pass

# Concrete Factory
class MacFactory(GUIFactory):
    def create_button(self) -> Button: return MacButton()
    def create_checkbox(self) -> Checkbox: return MacCheckbox()