import math
from logging import exception

#Make some classes

#  _ Stat blocks
# _ Charcter increases for Classes + Or specials specifics
# _ Customizable additions if I implement additional stat types or conditionals
# Monsters = Yes can be grouped, not always, mostly not
# Stat types; basic = ATCK & DEF - Most if not all [   ] will have these two stats


#Will include all types of stats in the game for referencing and input
Slist = ["ATCK", "DEF", "HP", "MAXHP"]
#           0    1        2        3    4


def add(x1,x2):
    return x1 + x2
def mult(x1,x2):
    return x1 * x2
def subtr(x1,x2):
    return x1 - x2
def divide(x1,x2):
    return x1/x2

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
        self.principal_values.setdefault(Slist[0],base_values[0]) #ATCk
        self.principal_values.setdefault(Slist[1],base_values[1]) #DEF
        self.principal_values.setdefault(Slist[2],base_values[2]) #HP
        self.principal_values.setdefault(Slist[3], base_values[3]) #MAXHP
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

        #||Example / translation||     "ATCK"  :     Reverse of --> INT(900) + principal_values "ATC"{0}
        # self.modifiers =               {keys(0) : cut("1i900") + self.principal_values[keys(0)]}
                                        # ^^^^ Combines CT_value and PRINCIPAL_VALUES as the 'values'


        #This whole thing adds all keys into each dictionary and sets their values to 0
        self.modifiers.update(dict.fromkeys(Slist, [self.converse_of_cut(0),self.converse_of_cut(0)]))
        self.stats.update(dict.fromkeys(keys(all=True), 0))


        # self.modifiers[self.keys(1)][0] = self.converse_of_cut( cut("1i900") + int( self.principal_values[self.keys(0)]) )
        # Modifiers - [ Creation Stage ]
        # {statistic name}, [modifiers]}

        #Establish stats based on principle values
        #Modifier's updates and changes (Not literally) principal values as reflected by stats


        for i in range(len(keys(all=True))):
            self.stats[self.keys(x=abs(i-1))]      =       self.principal_values[self.keys(x=abs(i-1))] + self.resolve_modifiers(self.keys(x=abs(i-1)))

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
    def cut(self, i="P0"):
        try:
            if i[0] == 'N': # negative value if it starts with N
                return int(-1 * int(i[1:len(i)]))

            elif i[0] == 'P': # remains a positive integer and returns everything after the Split
                return int(i[1:len(i)])

            elif i[0:3] == 'Fneg' or i[0:3] == 'fneg':
                return float(-1 * float(i[3:len(i)])) # Floating-point, negative number

            elif i[0:3] == 'Fpos' or i[0:3] == 'fpos': # Floating-point, positive number
                return float(i[3:len(i)])
        except TypeError or ValueError:
            try:
                return self.cut(self.converse_of_cut(int(i)))
            except ValueError:
                return exception(f"This value is Emo: {ValueError}")
    def converse_of_cut(self, i=900):
        if isinstance(i, str):  # if it is a string and not a INT or is a
            return exception(TypeError)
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
            return f"FloatingPointError: {FloatingPointError}"

    ### Copied over and slightly adjusted to suit the entirety of the class

    def get_stats_singular(self, search): #returns the stat value of the input Key
        search = str(search)
        if search in self.stats:     # Error prevention: Stat doesn't exist in STATS! - gud job past Connor-a-old-man.
            return self.stats[search]
    def get_stats(self):
        return self.stats
    def resolve_modifiers(self,search, advanced=False, * ,index = None,All=False):
        try:
            keys = self.keys(modifer=True, all=True) if All else [search]
            results = []

            # fix Principal values
            if set(Slist) != self.keys(modifer=False, all=True) and All:
                for i in set(Slist) - set(self.keys(modifer=False, all=True)):
                    self.principal_values[i] = 0

            for key in keys:
                print(f"key: {key}\npv is: {self.principal_values}Mods:  {self.modifiers}")
                pv = self.principal_values[key]

                mods = self.modifiers[key]

                # UNSOLVED VALUES
                if advanced: #Singular value
                    value = self.modifiers[key]
                    if index is not None: #Check inside singular value
                        value = value[index]
                    return value

                # SOLVED VALUES
                else:
                    if not All: #singular value
                        if isinstance(mods,list):
                            return (self.cut(mods[0]) * pv) + self.cut(mods[1])
                        else:
                            print("AHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHHh line 187")
                    elif isinstance(mods,list): #All values
                        if mods[1] != "P0":
                            value = (
                                    (pv * self.cut(i=mods[0]) )
                                    + self.cut(i=mods[1])
                            )
                        else:
                            print(f"SOmething BRo0k3n! in B00kl#n")
                        results.append(value)
                    else:
                        results.append(pv + self.cut(mods))
                # stats = ( pv * multiplier [___, !!!here!!!] 1) + addidtives [HERE, ___] 0
            return results

        except IndexError:  # error handling / exceptions
            raise IndexError(f"Index {index} out of range")
        except RecursionError:
            raise RecursionError(f"Recursion Error")
    def stats_update(self):
        for i in range(len(self.keys(all=True,modifer=True))):
            # print(self.principal_values,self.resolve_modifiers(None,All=True) )
            self.stats[self.keys(x=abs(i-1))]      =       self.principal_values[self.keys(x=abs(i-1))] + self.resolve_modifiers(self.keys(x=abs(i-1)))
        return self.stats
        # Currently incapable of using stats that do not exist in PRINCIPAL Values





    # everything Above is  ~ *somewhat* ~ Completed (For now)
    # Also: Keys; henceforth returns Modifier keys by default instead of PV's




    def edit_modifier_singular(self, __list__ = list):
        if isinstance(__list__, list):
            self.modifiers[__list__[0]] = __list__[1]
        else:
            exception(f"This is not a list. {TypeError}", TypeError,ValueError)
    # ----UNFINISHED!!!! ---------- #    # ----UNFINISHED!!!! ---------- #    # ----UNFINISHED!!!! ---------- #
    # ----UNFINISHED!!!! ---------- #    # ----UNFINISHED!!!! ---------- #    # ----UNFINISHED!!!! ---------- #
    # ----UNFINISHED!!!! ---------- #    # ----UNFINISHED!!!! ---------- #    # ----UNFINISHED!!!! ---------- #
    def edit_modifier_enmasse(self, __dict__ = dict):
        for i in self.modifiers & __dict__.keys():                  # Goes through all shared values
            if isinstance(__dict__[i],list): # Is it a list?
                self.modifiers[i] = [self.converse_of_cut(__dict__[i][0]), self.converse_of_cut(__dict__[i][1])]
            else:
                if isinstance(__dict__[i],str):
                    self.modifiers[i] = [__dict__[i], self.converse_of_cut(0)]
        else:                                                       # Unshared
            tempset = __dict__.keys() - Slist


            for i in tempset: # Adds missing keys into modifiers (with or without them being a string)
                Slist.append(i)

                if isinstance(__dict__[i],str):
                    bit_me_a_break = [__dict__[i], self.converse_of_cut(0)]
                else:
                    trickery_hominid_parasite = self.converse_of_cut(__dict__[i])
                    bit_me_a_break = [trickery_hominid_parasite,self.converse_of_cut(0)]
                self.modifiers[i] = bit_me_a_break


        for i in subtr(set(Slist),set(self.keys(modifer=True, all=True))):
            if self.keys(i,modifer=True,all=True) not in Slist:
                self.modifiers[i] = __dict__[i]
            else:
                temp_key = i
                self.modifiers[temp_key] = temp_key

        return self.modifiers



    def clear(self):
        # Will clear all additional attributes + modifiers from it
        #  > should actually remove duplicates and or null values
        return
        #  WIP -- WIP -- WIP -- WIP -- WIP -- WIP -- WIP --
    def principal_randomizer(self, howmuchrandomness):
        # Purpose and stuff:
        #           WILL Add some variability to health or def for monsters and bosses could have a (slightly) higher range of variability
        #                   [ OPTIONAL, Preferably wheighted to increase levels to average about a set number, OPTIONAL ]




        #   WIP --  WIP -- WIP -- WIP -- WIP -- WIP --
        return

# p = Stat_Block(Slist, [1,1,100,100])
# print(p.get_stats(), "p.print_stats")
# print(p.modifiers)
# print(p.stats_update(), "p.Stats_Update")
# print(p.edit_modifier_enmasse({Slist[0]:p.converse_of_cut(900),'LUCK':p.converse_of_cut(i=777),'SCON':876,Slist[1]:[900,2]}), "p.Edit_Enmasse")
# print(p.resolve_modifiers(None,All=True),f"\n{Slist}   <<<<<--THIS IS A LABELING WITHIN LINE 283!!!! ")
# Eventual '*Play*' Area   BELOW

player = Stat_Block(Slist, [1, 1,20,20])
opponent = Stat_Block(Slist,[1,0, 5, 5])
while True: #Proof of concept
    if player.get_stats_singular(Slist[2]) >= 1:
        print("\n","---"*10)
        print(' Player' + ' '*7 + 'Enemy')
        print(opponent.get_stats())
        for i in Slist:
            A,B = player.get_stats_singular(i), opponent.get_stats_singular(i)
            if A is None:
                A = ""
            if B is None:
                B = ""
            if A != "" and B != "":
                print(f'{i}:{" "* (7-(len(i)))}{A}{" " * (8 - (len(str(player.get_stats_singular(i)))))}{B}')
        DMG = player.get_stats_singular('ATCK') - (  opponent.get_stats_singular('DEF')/2  )
        print(opponent.resolve_modifiers('DMG',advanced=True))
        opponent.edit_modifier_singular(['HP',int(opponent.get_stats_singular('HP')) - int(DMG)])
        print(f"Player attacks! Dealt {DMG} damage to enemy({opponent.get_stats_singular('HP')}/{opponent.get_stats_singular('MAXHP')})")


        # player.stats_update()


# 'CYCLe' of the game --------------------------------------- agony.com/triple_decker-couch/
    #Create monster
    # Player attack / def > enemy attack/def
    # 1 Player decides to ATCk or DEF from enemy in turn based fashion, knowing the enemies next action for strategizing player reactions
    # 2 Automatically attck > Enemy attack, basically a caveman beating another monster-shaped caveman with clubs back and forth, DMG is calculated based on ATCK - (opposing DEF/2)
    # Or add both, IDK.\_> ^^ <_/
        # Repeat until death or enemy kill
            # on death reset stats and start cycle from beginning
            # On kill increase ATCK or DEF by 1 and  enemy stats increase slightly after a certain amount are killed [1,0,5,5] --> 5 kill later --> [2,4,3,3]


#### TO DO

# FIX max HP equalling 0
# Fix HP not being updated properly after being hit