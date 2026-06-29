# Overview

• Building lists in one line using comprehensions
• Understanding one-line anonymous functions
• Using Python’s built-in functions for list alteration
• Understanding recursive functions and how to improve them
• Writing the algorithm for Binary Search

## List comprehension Syntax

The syntax when using list comprehension depends on what you’re trying to write. The
general syntax structure for list comprehensions looks like the following:
>>> *result* = [ *transform* *iteration* *filter* ]
For example, when you want to populate a list, the syntax would have the following
structure:
>>> name_of_list = [ item_to_append for item in list ]
However, when you want to include an if statement, the comprehension would look
like the following:
>>> name_of_list = [ item_to_append for item in list if condition ]
The item will only be appended to the new list if the condition is met; otherwise, it
won’t include it. Lastly, if you would like to include an else condition, it would look like
the following:
>>> name_of_list = [ item_to_append if condition else item_to_append foritem in list ]
When using the else conditional within list comprehension, the first item will be
appended to the list only when the if statement proves True. If it is False, then the item
that comes after the else statement will be appended to the list.
