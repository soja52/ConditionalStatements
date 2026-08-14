costprice =float(input("enter the cp: "))
sellingprice =float(input("enter the sp: "))

if(sellingprice>costprice):
  print("profit")
  pt=sellingprice-costprice
  print("Total Profit={0100}".format(pt))
else :
  print("No profit!!!!")