from typing import Any
from queue import Queue

"""

    Homework/Assignment 2
    Introduction to Artificial Intelligence
    
    Contributing student:
        Eirik Wang Johansen - 151232
        
    boilerplate code from code_handout

"""



class CSP:
    def __init__(
        self,
        variables: list[str],
        domains: dict[str, set],
        edges: list[tuple[str, str]],
    ):
        """Constructs a CSP instance with the given variables, domains and edges.
        
        Parameters
        ----------
        variables : list[str]
            The variables for the CSP
        domains : dict[str, set]
            The domains of the variables
        edges : list[tuple[str, str]]
            Pairs of variables that must not be assigned the same value
        """
        self.variables = variables
        self.domains = domains

        # Binary constraints as a dictionary mapping variable pairs to a set of value pairs.
        #
        # To check if variable1=value1, variable2=value2 is in violation of a binary constraint:
        # if (
        #     (variable1, variable2) in self.binary_constraints and
        #     (value1, value2) not in self.binary_constraints[(variable1, variable2)]
        # ) or (
        #     (variable2, variable1) in self.binary_constraints and
        #     (value1, value2) not in self.binary_constraints[(variable2, variable1)]
        # ):
        #     Violates a binary constraint
        self.binary_constraints: dict[tuple[str, str], set] = {}
        for variable1, variable2 in edges:
            self.binary_constraints[(variable1, variable2)] = set()
            for value1 in self.domains[variable1]:
                for value2 in self.domains[variable2]:
                    if value1 != value2:
                        self.binary_constraints[(variable1, variable2)].add((value1, value2))
                        self.binary_constraints[(variable1, variable2)].add((value2, value1))

    def ac_3(self) -> bool:
        """Performs AC-3 on the CSP.
        Meant to be run prior to calling backtracking_search() to reduce the search for some problems.
        
        Returns
        -------
        bool
            False if a domain becomes empty, otherwise True
        """
        # YOUR CODE HERE (and remove the assertion below)
        #assert False, "Not implemented"
        """
        Arc(directed edge)-consistency
        Xi is arc-consistent with Xj if for every value in Di there exists a value in Dj whose
        assignments would not violate any constraint
            • Only binary (two-variable) constraints considered
        """
        agenda = Queue() # what needs to be done
        for (xi, xj) in self.binary_constraints.keys(): # populate the agenda with all arcs
            agenda.put((xi, xj))
        
        while not agenda.empty():
            (xi, xj) = agenda.get() # check if xi is arc-consistent with xj
            bin = set() # values to be removed from Di
            for i in self.domains[xi]: # all values in Di
                keep_i = False
                for j in self.domains[xj]: # all values in Dj
                    if ( 
                        (xi, xj) in self.binary_constraints and
                        (i, j) not in self.binary_constraints[(xi, xj)]
                    ) or (                                                  # copy pasta from construtor
                        (xj, xi) in self.binary_constraints and
                        (j, i) not in self.binary_constraints[(xj, xi)]
                    ): # violation
                        continue # keep_i is already False. checking if it satisfies constraint with other j's
                    else:
                        keep_i = True 
                        break
                
                if not keep_i: bin.add(i) # i has no corresponding j that satisfies the constraint
                
            if bin: 
                self.domains[xi] -= bin # remove values that violate constraints
                if not self.domains[xi]: return False # method desc: False if a domain becomes empty
            
                for arc_a, arc_b in self.binary_constraints.keys():
                    if xi == arc_b: # if the domain of xi was changed, all arcs with xi on the right side need to be rechecked
                        agenda.put((arc_a, arc_b))
                
        return True
    

    def backtracking_search(self) -> None | dict[str, Any]:
        num_called = 0 # c) number of times backtrack is called
        num_failures = 0 # c) number of times backtrack returns failure
        """Performs backtracking search on the CSP.
        
        Returns
        -------
        None | dict[str, Any]
            A solution if any exists, otherwise None
        """
        def backtrack(assignment: dict[str, Any]):
            nonlocal num_called, num_failures
            num_called += 1
            # YOUR CODE HERE (and remove the assertion below)
            #assert False, "Not implemented"
            """
            if assignment is complete then return assignment 
            var <- select_unassigned_variable(csp,assignment)
            for each valuie in order_domain_values(csp, var , assignment) do 
                if value is consistent with assignment then 
                    add {var = value} to assignment 
                    inferences <- inference(csp, var, value) X
                    if inferences != failure then X
                        add inferences to csp X
                        result <- backtrack(csp, assignment)
                        if result != failure then return result 
                        remove inferences from csp X
                    remove {var = value} from assignment
            return failure
            """
            
            if is_complete(assignment): return assignment # if assignment is complete then return assignment 
            var = select_unassigned_variable(assignment) # var <- select_unassigned_variable(csp,assignment)
            for value in order_domain_values(var): # for each valuie in order_domain_values(csp, var , assignment) do      
                if is_consistent(assignment,value, var): # if value is consistent with assignment then
                    assignment[var] = value # add {var = value} to assignment
                    result = backtrack(assignment) # result <- backtrack(csp, assignment)
                    if result: return result # if result != failure then return result
                    assignment.pop(var) # remove {var = value} from assignment
            num_failures += 1
            return None # return failure
            
        def is_consistent(assignment, i, xi):
            for xj, j in assignment.items():
                if ( 
                    (xi, xj) in self.binary_constraints and
                    (i, j) not in self.binary_constraints[(xi, xj)]
                ) or (                                                  # copy pasta from construtor
                    (xj, xi) in self.binary_constraints and
                    (j, i) not in self.binary_constraints[(xj, xi)]
                ): # violation
                    return False
            return True # consistent
        
        def is_complete(assignment):
            return len(assignment) == len(self.variables)
            
        def select_unassigned_variable(assignment):# return any unassigned variable.
            for variable in self.variables:
                if variable not in assignment:
                    return variable
            return None
        
        def order_domain_values(var): #any ordering for the given variable is fine.
            return self.domains[var]
        
        def inference(var, value): #no inference needs to be performed during the backtracking search
            return True
        
        res = backtrack({})
        print('calls',num_called,'failiures', num_failures) # c) print number of calls and failures
        return res



def alldiff(variables: list[str]) -> list[tuple[str, str]]:
    """Returns a list of edges interconnecting all of the input variables
    
    Parameters
    ----------
    variables : list[str]
        The variables that all must be different

    Returns
    -------
    list[tuple[str, str]]
        List of edges in the form (a, b)
    """
    return [(variables[i], variables[j]) for i in range(len(variables) - 1) for j in range(i + 1, len(variables))]
