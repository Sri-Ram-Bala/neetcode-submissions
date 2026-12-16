class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        i = 0
        product = 1
        is_zero = False
        count_0 = 0
        for x in nums:
            if x != 0:
                product *= x
            else:
                is_zero = True
                count_0 += 1
        product_of_nums = []
        for n in nums:
            if is_zero and n == 0 and count_0 <= 1:
                except_self = product
            elif is_zero:
                except_self = 0
            else:
                except_self = int(product / n)
            product_of_nums.append(except_self)
        return product_of_nums

