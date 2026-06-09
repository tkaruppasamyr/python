from typing import List, Dict, Any, Union, Optional, Tuple, Iterable, Callable, Set, Mapping, Sequence, MutableSequence,NewType
from collections import Counter

Number = Union[int, float]


class DataProcessor:

    @staticmethod
    def filter_numbers(data:List[Number], threshold:Number) -> List[Number]:
        """Return numbers greater than the threshold."""
        return [x for x in data if x > threshold]
    
    @staticmethod
    def summarize_numbers(data:List[Number]) -> Dict[str, Number]:
        """Return a dictionary with the min, max, and average of the numbers."""
        if not data:
            return {"min": 0, "max": 0, "average": 0}
        return {
            "min": min(data),
            "max": max(data),
            "sum": sum(data),
            "average": float(f"{sum(data) / len(data):.2f}"),
        }
    
    @staticmethod
    def unique_sring(data:List[str]) -> Set[str]:
        """Return a set of unique strings."""
        return set(data)

    @staticmethod
    def merge_dicts(*dicts:Dict[str,Number])->Dict[str,Number]:

        """Merge multiple dicts and sum values with the same keys."""
        resul: Dict[str, Number] = {}
        for d in dicts:
            for key,value in d.items():
                resul[key] = resul.get(key,0) + value
        return resul

    @staticmethod
    def tuple_stats(data: List[Tuple[str, Number]]) -> Dict[str, Number]:
        """Aggregate tuple data into a dict."""
        result: Dict[str, Number] = {}
        for name, value in data:
            result[name] = result.get(name, 0) + value
        return result
    
    @staticmethod
    def list_comprehension(data:List[Number]) -> List[Number]:
        """Given a list of numbers, return a list of squares of only the even numbers but in descending order"""
        return sorted([n**2 for n in data if n % 2 == 0], reverse=True)
    
    @staticmethod
    def comprehension_dict(*dictdata:Dict[str, Dict[str, str]]) -> Dict[str, str]:
        """Flatten nested department-employee dictionaries into a single dictionary."""
        result: Dict[str, str] = {emp_id: name for dept in dictdata for emp_id, name in dept.items()}
        return result
    
    @staticmethod
    def tuple_unpack_fun_pgm(data:List[Tuple[str, int]]) -> List[Tuple[str, int]]:
        """Given a list of tuples (name, age), find the oldest person."""
        return max(data, key=lambda x: x[1])
    
    @staticmethod
    def set_opt_dataclean(*dictdata:Dict[str, str])->  Dict[str, str]:
        """Find unique words used in two documents (remove common stopwords)."""
        unique_words:Dict[str, str]=(dictdata[0] | dictdata[1])-dictdata[2]
        return unique_words
    
    @staticmethod
    def aggregate_data(*dictdata:Dict[str, str])-> Dict[str, int]:
        """Aggregate sales data from multiple branches using collections.Counter."""
        
        total_sales = Counter(dictdata[0]) + Counter(dictdata[1])
        return dict(total_sales)
    
    @staticmethod
    def mixed_data_type_number(data:List[Any])->List[Number]:
        """Given a list of mixed data types, return a list of numbers."""
        return [x for x in data if isinstance(x, (int, float))]
    
    @staticmethod
    def mixed_data_type_string(data:List[Any])->List[str]:
        """Given a list of mixed data types, return a list of strings."""
        return [x for x in data if isinstance(x, str)]
    
    def mixed_data_type_tuple(data:List[Any])->List[Tuple[str, int]]:
        """Given a list of mixed data types, return a list of tuples."""
        return [x for x in data if isinstance(x, tuple)]
        


if __name__ == "__main__":

    numbers = [10, 25, 5, 60, 30, 25]
    strings = ["apple", "banana", "apple", "orange", "banana"]
    dict1 = {"a": 10, "b": 5}
    dict2 = {"a": 15, "c": 20}
    tuples = [("Alice", 10), ("Bob", 5), ("Alice", 20)]
    numbers_list = [10, 3, 7, 8, 12, 5, 14]
    employees = {
    "IT": {"E1": "Alice", "E2": "Bob"},
    "HR": {"E3": "Charlie", "E4": "Diana"},
    }
    doc1 = {"python", "flask", "sql", "docker", "the", "is"}
    doc2 = {"django", "python", "api", "docker", "the", "is"}
    stopwords = {"the", "is"}

    branch1 = {"apple": 30, "banana": 10, "orange": 5}
    branch2 = {"apple": 15, "banana": 20, "grape": 25}
    data = [10, "apple", (1, 2), 25, "banana", (5, 6)]
    
    print("Filter Number : ",DataProcessor.filter_numbers(numbers,20))
    print("Summarize Number : ",DataProcessor.summarize_numbers(numbers))
    print("unique string : ",DataProcessor.unique_sring(strings))
    print("merge dict : ",DataProcessor.merge_dicts(dict1,dict2))
    print("tuple stats : ",DataProcessor.tuple_stats(tuples))
    print("List comprehension ", DataProcessor.list_comprehension(numbers_list))
    print("Nested Dictionary Transformation : ",DataProcessor.comprehension_dict(employees))
    print("Tuple Unpacking : ",DataProcessor.tuple_unpack_fun_pgm(tuples))
    print("Set Operations for Data Cleaning : ",DataProcessor.set_opt_dataclean(doc1,doc2,stopwords))
    print("Dictionary Aggregation : ",DataProcessor.aggregate_data(branch1,branch2))
    print("Mixed Data Type Number : ",DataProcessor.mixed_data_type_number(data))
    print("Mixed Data Type String : ",DataProcessor.mixed_data_type_string(data))
    print("Mixed Data Type Tuple : ",DataProcessor.mixed_data_type_tuple(data))
