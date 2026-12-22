Q - Why is LibraryItem abstract, and what happens if DVD forgets to write late_fee()?

A - theLibraryItem class has abstract because it needs to add late_fee method inside abstractmethod and if DVD forgets to write late_fee() method then python will raise an error because methods inside abstractmethod needs to be written in all child classes

Q - What happens when you read item.__available from outside the class, and why do we use is_available() instead?

A - we use is_available to check if the item is available or not by returning current value of self.__available
we can not read item.__available from outside the class because it is private variable

Q - What is the difference between LibraryItem.total_items and self.title?
A - Library.total_items is class attribute shared by every item and it keeps track of total items created
self.title is used to store name of the item