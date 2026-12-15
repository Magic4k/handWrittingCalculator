
class CalculationHandler():

    def __init__(self, results) -> None:
        # Box Coordinates 
        self.boxes_coordinates = []
        self.confidence_scores = []
        self.p_class_names = []
        self.boxes_coordinates.append([row for row in results[0].boxes.xyxy.tolist()])
        # Confidence scores
        self.confidence_scores.append([row for row in results[0].boxes.conf.tolist()])
        # Predicted class names (unsorted)
        class_indices = results[0].boxes.cls.tolist()
        self.p_class_names = [results[0].names[int(cls)] for cls in class_indices]
        
    
    def solve_equation(self):
        equation = self.extract_equation()
        # solve math equation
        print(f"Math Equation : {equation}" )
        try:
            # Try to evaluate the equation
            result = eval(equation)
            return equation,result
            
        except Exception as e:
            # If the equation is invalid
            print(f"Error in solving equation: {e}")
            return equation,f" Sorry : Error in solving equation: {equation}"
            
        
    def extract_equation(self):
        # Combine boxes with their predicted class names
        combined = self.combine_boxes_classes()
        # Sort the combined list based on the x1 coordinate
        sorted_combined = self.sort_boxes(combined)
        # print(sorted_combined)
        equation = self.gather_equation(sorted_combined)
        return equation  # Return the equation
    
    
    def combine_boxes_classes(self) -> list:
        #Combine boxes with their corresponding class names into tuples (pairs of iterable elements).
        list_of_boxes = self.boxes_coordinates[0]   #get pure list of lists
        combined = [(box, class_name) for box, class_name in zip(list_of_boxes, self.p_class_names)]
        return combined

    def sort_boxes(self, combined: list) -> list:
        #Sort the combined list of boxes and class names based on the x1 coordinate.
        sorted_combined = sorted(combined, key=lambda item: item[0][0])  # Sort by x1 axis
        return sorted_combined
        
    def gather_equation(self ,sorted_combined : list) -> str:
        
        equation : list = []
        for box,predicted_element in sorted_combined :
            equation.append(self.process_element(predicted_element))
        #return string of equation
        
        return ''.join(equation)
    
    def process_element(self,predicted_element : str) -> str :
        # takes each element ,returns related math element 
        operations = {
                        '0':'0',
                        '1': '1',
                        '2': '2',
                        '3': '3',
                        '4': '4',
                        '5': '5',
                        '6': '6',
                        '7': '7',
                        '8': '8',
                        '9': '9',
                        'plus': '+',
                        'minus': '-',
                        'prod': '*',
                        'div': '/',
                        'equal': '=',
                        'par_cl': ')',
                        'par_op': '('
                    } 
        if predicted_element != "equal" :  
            return operations.get(predicted_element)  # ignore '=' to be calculated
        else :
            return ''
