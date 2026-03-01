  ## Q3 = ans is 3

# def majority_element(nums):
#     count = 0
#     winner = None

#     for num in nums:
#         if count == 0:
#             winner = num

#         if num == winner:
#             count += 1
#         else:
#             count -= 1

#     return winner

# nums = [3, 3, 4, 2, 3, 3, 3]
# print(majority_element(nums))



#Q4  True



# q5 
# nums = [1,2,3,1,1,1,2,2,3,1,2,1,1,1]

# def major(nums):
#     score=0
#     leader=None
    
#     for num in nums:
#         if score==0:
#             leader = num
            
#         if num == leader:
#             score+=1
#         else:
#             score-=1
#         return leader
    
# find= major(nums)

# print(find)
            
            
  #Q 6           
  # def majority(nums):
  #   count = 0
  #   winner = None

  #   for num in nums:
  #       if num == winner:
  #           count += 1
  #       else:
  #           count -= 1

  #   return winner 