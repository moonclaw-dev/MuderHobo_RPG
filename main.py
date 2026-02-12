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
    def __init__(self, Slist, base_values ):
        # Principle = base stats no changes
        #   >  Dual function as including Default values (IE: presets)
        # Stats is actual values and display
        #   >  Stats; includes modifiers and can be edited through the class itself by changing its modifiers


        # Keys for the Principal_values{} are to be pulled from.... (Slist; external input)
        self.principal_values = {}
        self.modifiers = {}
        self.stats = {}
        self.principal_values.setdefault(Slist[0],base_values[0])
        self.principal_values.setdefault(Slist[1],base_values[1])
        # What it should be: (EX has ATCK + DEF by default) { "ATCK" : 5 , "DEF", 7 }
        # > Basically a constant amongst all Statblocks


        # to seperate principle values'; values
        def keys( x=0, all=False, modifer=False):
            try:
                if not all:
                    if modifer:
                        return str(list(self.modifiers.keys())[x])
                    elif not modifer:
                        return str(list(self.principal_values.keys())[x])
                else:
                    if modifer:
                        return list(self.modifiers.keys())
                    elif not modifer:
                        return list(self.principal_values.keys())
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


        #This whole thing adds all keys into each dictionary and sets their values to 0
        self.modifiers.update(dict.fromkeys(keys(all=True), [0,0,0,0]))
        self.stats.update(dict.fromkeys(keys(all=True), 0))


        self.modifiers[self.keys(1)][0] = ( cut("1i900") + int( self.principal_values[keys(0)]) )
        # Modifiers - [ Creation Stage ]
        # {statistic name}, [modifiers]}

        #Estavlish stats based on principle values
        #Modifier's updates and changes (Not literally) principal values as reflected by stats


        for i in range(len(keys(all=True))):
            print(list(self.modifiers[keys(x=abs(i-1))])[0])
            self.stats[keys(x=abs(i-1))]      =       self.principal_values[keys(x=abs(i-1))] + list(self.modifiers[keys(x=abs(i-1))])[0]
        # print(self.stats)

        # takes all PV's and appends or updates Stats to equal it
        ### Stats ==> (becomes) ==> Base values

    def keys(self,x=0, all=False, modifer=True):
        try:
            if not all:
                if modifer:
                    return str(list(self.modifiers.keys())[x])
                elif not modifer:
                    return str(list(self.principal_values.keys())[x])
            else:
                if modifer:
                    return list(self.modifiers.keys())
                elif not modifer:
                    return list(self.principal_values.keys())
        except IndexError:
            return None # Changes:: modifier has been set to be True by default ||
    def cut(self, i="P900"):
        try:
            if i[0:1] == 'N':
                return int(-1 * int(i[2:len(i)]))
            # negative value if it starts with 0
            elif i[0:1] == 'P':
                return int(i[2:len(i)])
            # remains a positive integer and removes everything after the Split
            elif i[0:4] == 'Fneg' or i[0:4] == 'fneg':
                return float(-1 * float(i[5:len(i)]))
            # Floating-point, negative number
            elif i[0:4] == 'Fpos' or i[0:4] == 'fpos':
                return float(i[5:len(i)])
            # Floating-point, positive number
        except:
            try:
                return self.cut(self.converse_of_cut(i))
            except:
                return None
    def converse_of_cut(self, i=900):
        if isinstance(i, str):  # if it is a string and not a INT or is a
            return None
        try:
            if isinstance(i, float):  # if it is a floating point, or decimal
                if i >= 0:
                    return f"Fpos{i}"  # if it is a floating point(decimal), AND it is positive will return a positive type Formatted string
                elif i < 0:
                    return f"Fneg{i}"  # if it is a floating point(decimal), AND it is negative will return a negative type Formatted string
            else:  # whole numbers
                if i >= 0:
                    return f"P{i}"  # returns a positive type Formatted string
                elif i < 0:
                    return f"N{i}"  # returns a negative type Formatted string
        except FloatingPointError:
            return None

    ### Copied over and slightly adjusted to suit the entirety of the class

    def get_stats_singular(self, search): #returns the stat value of the input Key
        search = str(search)
        if search in self.stats:     # Error prevention: Stat doesn't exist in STATS! - gud job past Connor-a-old-man.
            return self.stats[search]
    def get_stats(self):
        return self.stats
    def resolve_modifiers(self,search, advanced=False, * ,index = None,all=False):
        try:
            if advanced and all:
                return self.modifiers[self.keys(modifer=True,all=True)]
            else:
                return self.modifiers[search]
        except IndexError:
            raise IndexError(f"Index {index} out of range")






    # everything Above is  ~ *somewhat* ~ Completed (For now)
    # Also: Keys; henceforth returns Modifier keys by default instead of PV's



    def stats_update(self, multiplication=True):
        temp = {} # Initializes placeholder
        self.modifiers[self.keys(0)] = self.converse_of_cut(0.588)
        [self.converse_of_cut(0),self.converse_of_cut(0), self.converse_of_cut(0), self.converse_of_cut(0)]


    def edit_modifier_enmasse(self, __dict__ = dict): ### Don't forget to turn me off
        



        # output,temp = [],[]
    #
    #         if should_return_currentVAL:
    #             output.append(self.modifiers)
    #         # Sections = a list of STATS and their values ( can include addition and multiplication )
    #         try:
    #             SK = Sections.keys()
    #             only_in_d1 = SK - self.keys(modifer=True, all=True)
    #             only_in_d2 = self.keys(modifer=True, all=True) - SK
    #             both_in_d1_and_d2 = set(self.keys(modifer=True, all=True)) & SK
    #
    #             if comparison:
    #                 print(f"Keys that can only found in Sections: {only_in_d1}, and the keys only found in Modifiers: {only_in_d2}, finally the keys that are shown in both: {both_in_d1_and_d2}")
    #
    #             for k in list(SK): # make normal integers be placed in temp, ie sections(simplified) { 0 , [5,2], 9, 19, 20 } ====>>> temp = [ 0, False, 9, 19, 20 ]
    #                 if not isinstance(Sections[k],list): # For single values without list tyoe values.
    #                     temp.append(Sections[k])
    #                 else:
    #                     temp.append(False) # just spacing
    #
    #             for i in range(len(temp)): # Edits modifiers to become full integers where applicable
    #                 print(f"{i}  temp is: {temp}   Sk is {SK}")
    #                 if i:
    #                     PLACEHOLDER = int(temp[i])
    #                     if PLACEHOLDER and Slist[i] in Sections.keys():
    #                         print(True)
    #                         self.modifiers[self.keys(i,modifer=True)] = self.converse_of_cut(PLACEHOLDER)
    #                     elif set(self.keys(modifer=True,all=True)) & set(temp):
    #                         continue
    #                 else:
    #                     Slist.append(list(SK)[i])
    #                     print(Slist)
    #
    #
    #             for k in both_in_d1_and_d2:# Modifies the shared stats into lists.
    #                 if isinstance(Sections[k],list) and len(Sections[k]) == 2:
    #                     self.modifiers[k] = [self.converse_of_cut(Sections[k][0]), self.converse_of_cut(Sections[k][1])]
    #
    #                 print(self.modifiers)
    #
    #             print(list(SK))
    #
    #
    #             output.append(self.modifiers)
    #             return output
    #         except TypeError:
    #             return f"TypeError: {TypeError}"




            # Pemdas ***MDAS*** Multi, divise, add, subtract


        self.stats[self.keys()] = 0 # Set all Stats to 0, while Temp holds onto all previous values
        # Expression solving IN PROGRESS ____________________________-


        # Currently incapable of using stats that do not exist in PRINCIPAL Values

        return self.stats


    def clear(self):
        # Will clear all additional attributes + modifiers from it
        #  > should actually remove duplicates and or null values
        return
        #  WIP -- WIP -- WIP -- WIP -- WIP -- WIP -- WIP --

    def edit_modifier_singular(self, should_return_currentVAL = False, modifier=None):
        if should_return_currentVAL:
            return self.modifiers[modifier]
        return None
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


p = Stat_Block(Slist, [1,1])
print(p.get_stats(), "P.print")
print(p.stats_update())

# Eventual '*Play*' Area   BELOW


# while True:
#     break






# Notes from last time:





# Allow the stats to 'Update' every time Modifiers are changed
# Always add a blank value or set a default upon adding a new SLIST stat into the modifiers
# When Modifiers gains new keys (new stat || types) also require the principal values for the new stat, and add the new key to Stats
# add multiplicative, divisive, additive, and subtractive SPACERS that function in converse_of_cut





# Completed

#    1.20.2026 (January 20, 2026)

# Fixed the 'first' keys function to be lists when outputting all keys instead of a hot mess of strings.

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