import math

#Make some classes

#  _ Stat blocks
# _ Charcter increases for Classes + Or specials specifics
# _ Customizable additions if I implement additional stat types or conditionals
# Monsters = Yes can be grouped, not always, mostly not
# Stat types; basic = ATCK & DEF - Most if not all [   ] will have these two stats


#Will include all types of stats in the game for referencing and input
Slist = ("ATCK", "DEF", "HP", "MAXHP")
#           0    1        2        3    4

class Stat_Block:
    def __init__(self, Slist):
        # Principle = base stats no changes
        #   >  Dual function as including Default values (IE: presets)
        # Stats is actual values and display
        #   >  Stats; includes modifiers and can be edited through the class itself by changing its modifiers




        # Keys for the Principal_values{} are to be pulled from.... (Slist; external input)
        self.principal_values = {}
        self.modifiers = {}
        self.principal_values.setdefault(Slist[0],0)
        self.principal_values.setdefault(Slist[1],0)
        # What it should be: (EX has ATCK + DEF by default) { "ATCK" : 5 , "DEF", 7 }
        # > Basically a constant amongst all Statblocks


        # to seperate principle values'; values
        def keys(x = 1, all = False, modifer = False):
            if all != False and modifer != True:
                return list(self.principal_values.keys())
            try:
                if modifer:
                    return str(list(self.modifiers.keys())[x])
                return str(list(self.principal_values.keys())[x])
            except IndexError:
                return None


        def cut(i = "0i900"):
            try:
                if i[0:1] == '0':
                    return int(-1*int(i[2:len(i)]))
                # negative value if it starts with 0
                elif i[0:1] == '1':
                    return int(i[2:len(i)])
                # remains a positive integer and removes everything after the Split
                elif i[0:4] == 'Fneg' or i[0:4] == 'fneg':
                    return float(-1*float(i[5:len(i)]))
                #Floating-point, negative number
                elif i[0:4] == 'Fpos' or 'Fpos':
                    return float(i[5:len(i)])
                #Floating-point, positive number
            except:
                return None

        def converse_of_cut(i = 900):
            if isinstance(i, str): #if it is a string and not a INT or is a
                return None
            try:
                if isinstance(i, float):  # if it is a floating point, or decimal
                    if i >= 0:
                        return f"Fpos{i}"  # if it is a floating point(decimal), AND it is positive will return a positive type Formatted string
                    elif i < 0:
                        return f"Fneg{i}"  # if it is a floating point(decimal), AND it is negative will return a negative type Formatted string
                else: #whole numbers
                    if i >= 0:
                        return f"1X{i}" # returns a positive type Formatted string
                    elif i < 0:
                        return f"0X{i}" # returns a negative type Formatted string
            except FloatingPointError:
                return None

        #||Example / translation||     "ATCK"  :     Reverse of --> INT(900) + principal_values "ATC"{0}
        # self.modifiers =               {keys(0) : cut("1i900") + self.principal_values[keys(0)]}
                                        # ^^^^ Combines CT_value and PRINCIPAL_VALUES as the 'values'
        for i in range(len(keys(all=True))):
            self.modifiers[f"{keys(all=True)[i]}"] = 0

        self.modifiers[f"{self.keys(0)}"] = ( cut("1i900") + int( self.principal_values[keys(0)]) )
        # Modifiers - [ Creation Stage ]
        # {statistic name}, [modifiers]}

        #Estavlish stats based on principle values
        #Modifier's updates and changes for specifications handled by its classes

        print(self.modifiers)

        self.stats = {}
        for i in range(len(keys(all=True))):
            self.stats[f"{keys(all=True)[i]}"]      =       self.principal_values[list(keys(all=True))[i]] + self.modifiers[list(keys(all=True))[i]]
        # print(self.stats)

        # takes all PV's and appends or updates Stats to equal it
        ### Stats ==> (becomes) ==> Base values

    def keys(self,x=0, all=False, modifer=True):
        if all != False and modifer != True:
            return list(self.principal_values.keys())
        try:
            if all == False:
                if modifer == True:
                    return str(list(self.modifiers.keys())[x])
                elif modifer != True:
                    return str(list(self.principal_values.keys())[x])
            else:
                if modifer == True:
                    return str(list(self.modifiers.keys())[x])
                elif modifer != True:
                    return str(list(self.principal_values.keys())[x])
        except IndexError:
            return None
        
    def get_stats_singular(self, search): #returns the stat value of the input Key
        search = str(search)
        if search in self.stats:     # Error prevention: Stat doesn't exist in STATS! - gud job past Connor-a-old-man.
            return self.stats[search]
    def get_stats(self):  #Return all stats
        return self.stats



    # everything Above is  ~ *somewhat* ~ Completed (For now)
    # NOTE: modifiers are not yet applied, only base stats affect Stats
    # Also: Keys; henceforth returns Modifier keys by default instead of PV's



    def stats_update(self):
        print( self.get_stats_singular('ATCK') + self.modifiers['ATCK'] )
        self.stats[self.keys()] = 0
        temp = {}
        for i in range(len(self.keys(all=True))):
            print(self.principal_values)
            temp[self.keys(all=True)]   =       self.principal_values[f"{self.keys(x=abs(i-1))}"] + self.modifiers[f"{self.keys(x=abs(i-1))}"]
        if self.get_stats == temp:
            print("They equal")
        # Currently incapable of using stats that do not exist in PRINCIPAL Values

        return self.stats


    def clear(self):
        # Will clear all additional attributes + modifiers from it
        #  > should actually remove duplicates and or null values
        return
        #  WIP -- WIP -- WIP -- WIP -- WIP -- WIP -- WIP --

    def edit_modifier_singular(self, should_return_currentVAL = False, modifier=None):
        if should_return_currentVAL == True:
            return self.modifiers[modifier]
        return
        #  WIP -- WIP -- WIP -- WIP -- WIP -- WIP -- WIP --
    def edit_modifier_enmasse(self, Sections , should_return_currentVAL = False):
        #Sections = a list of STATS and their values ( can include addition/subtraction )
        return
        #  WIP -- WIP -- WIP -- WIP -- WIP -- WIP -- WIP --




    def principal_randomizer(self, howmuchrandomness):
        # Purpose and stuff:
        #           WILL Add some variability to health or def for monsters and bosses could have a (slightly) higher range of variability
        #                   [ OPTIONAL, Preferably wheighted to increase levels to average about a set number, OPTIONAL ]




        #   WIP --  WIP -- WIP -- WIP -- WIP -- WIP --
        return


p = Stat_Block(Slist)
print(p.get_stats(), "P.print")
print(p.stats_update())

# Eventual '*Play*' Area   BELOW


# while True:
#     break






# Notes from last time:




# Create the modification functions for Modifiers
# Allow the stats to 'Update' every time Modifiers are changed
# Always add a blank value or set a default upon adding a new SLIST stat into the modifiers
# Allow update to function even if STATS does not yet include a new KEY if added into MODIFIERS but unimplemented in PRINCIPLE VALUEs






# Completed
#    1.07.2026 (January 7, 2026) -------------

# Rewrote some notes
# A wild Logan has been Aqcuired!
# I have begun work on stats_updatew


#     12.17.2025 (December 17, 2025) -----

# Fixed cut and allow the transition of values to - && - from strings w/ spacing and specific formatting [I.E. Fneg, Fpos, for floatingpoint values(IE decimals)]# Converse-of-cut: will change a number into its string equivalent; to be used with Cut()
# Added floating point functionality to 'Cut"
#   > Allows the use of decimals in the format of a string to be cut out of said string
# Remove the values drawn out of PRINCIPAL VALUES out of MODIFIERS and only keep modifiers as a string that can be cut out by CUT

#     12.10.2025 (December 10, 2025) -----

# create modifying "string" for modifiers - IE " 1i99928 "
#   Follows the binary style of a prefix of 1 or 0
    # 1 is negative
    # 0 is positive
        #               To access base integer the string must be cut from it, then changed into an integer using int(), and finally multiplied by -1 respectively.
#   -- -- will be used to create MODIFIER dictionary (#), using BASE STATS (*IN PROGRESS*), then the reformated integer ^ as a two-part list for each individual stat
    # After 'modifiers' dictionary is created, the STATS will be changed applying the integer and base values

# Make a string for applying negative and positive numbers and do as the notes say
# Fix the issue of inputting base stats in its entirety as a string, and reformat this system by using the ^ above