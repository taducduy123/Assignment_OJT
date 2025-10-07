def rating_employee(workload, base_workload = 6):
    longest_interval = 0
    counter = 0
    for i in range(len(workload)):
        if workload[i] > base_workload:
            counter += 1
            longest_interval = max(longest_interval, counter)
        else:
            counter = 0
    return longest_interval


workload = [3, 3, 3, 3, 3]
base_workload = 6
print(rating_employee(workload))