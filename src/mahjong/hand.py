import inspect

# Assune that the given parameters are in the right format.-> not modular, should include basic checks and edge cases for direct use.
# assume sorted into melds and melds are sorted.
# where to calculate fu? with the yaku or seperate
# maybe include all methods from mahjong in here, for it to be a more inclusive and self reliant class

class CountYaku:
    def __init__(self):
        self.handSorted = False
        self.achievedYaku = []
        self.yaku = ['riichi', 'menzentsumo', 'pinfu', 'iipeikou', 'ryanpeikou', 'yakuhai', 'shousangen', 'daisangen', 'shousuushi', 'daisuushi', 'tanyao', 'sanshokudoujun', 'ittsu', 'chanta', 'junchan', 'honroutou', 'chinroutou', 'tsuuiisou', 'toitoi', 'sanankou', 'suuankou', 'sankantsu', 'suukantsu', 'sanshokudoukou', 'honitsu', 'chinitsu', 'ryuuiisou', 'chuurenpoutou']
        self.han = 0
        self.fu = 0

    def checkFormat(hand): #assert if the hand has valid tiles, ignoring if there is a valid yaku
        if len(hand) < 14:
            return False
        
        for tile in hand:
            if len(tile) != 2:
                return False
            if tile[0] in suit:
                if not 0<int(tile[1])<10:
                    return False
            elif tile[0] in honours:
                match tile[0]:
                    case "d":
                        if not tile[1] in ["r", "g" "w"]:
                            return False
                    case "w":
                        if not tile[1] in ["e", "s", "w", "n"]:
                            return False
            else:
                return False

        return True

    # sort hand into 4 melds and a pair, what about yakumans? ->  only kokushi is special (not conforming to standard) + chitoitsu
    # change the breaks to a raise for error
    # need to account for kans
    def sortHand(hand):
        #Can refactor so that only hand is needed, no meld variable 
        groups = []
        look = 0
        hand.sort()
        while True:
            if look+2>len(hand): #if there still exist hand[look] and hand[look+1] there must be a double error
                break
            meld = hand[look:look+3]
            if not meld[0][0]==meld[1][0]:
                break
                #wrong hand, how can the first tile suit not be equal to the second?
            if len(meld)==2 or not meld[1][0]==meld[2][0]:
                #minimum double
                if meld[0]==meld[1]:
                    #double
                    groups.append(meld[0:2])
                    look+=2
                elif int(meld[0][1])+1 == int(meld[1][1]): # backtrack
                    groups[-1].pop(-1)
                    look-=1
            elif meld[0]==meld[1] and meld[1]==meld[2]: # triple
                groups.append(meld)
                look+=3
                # try to add a kan meld formation here.
            elif int(meld[0][1])+1 == int(meld[1][1]) and int(meld[1][1])+1 == int(meld[2][1]): # sequence
                groups.append(meld)
                look+=3
            elif all(int(hand[look+offset][1])+1 == int(hand[look+2+offset][1]) and int(hand[look+2+offset][1])+1 == int(hand[look+4+offset][1]) for offset in [0,1]):
                # in case of a ippeikou meld eg. 2,2,3,3,4,4
                groups.append(hand[look:look+6:2])
                groups.append(hand[look+1:look+7:2])
                look+=6
        return groups

    def setHand(self, pHand, pDora, pRiichi, pTsuron, pOpen, pSeat):
        self.__reset()

        self.dora = pDora
        self.riichi = pRiichi
        self.tsuron = pTsuron
        self.open = pOpen
        self.seat = pSeat
        if checkFormat(pHand):
            try:
                self.hand = sortHand(pHand)
            except ValueError:
                if chiitoitsu(pHand):
                    self.han = 2
                    self.fu = 25
                    # ensure that the score method cannot run after chiitoitsu has been set.
                elif kokushi(pHand):
                    
                else:
                    raise ValueError("Hand could not be sorted into correct format and not in chiitoitsu or kokushi")
        else:
            raise ValueError("Hand is not in the right format")

    def __reset():
        self.achievedYaku = []
        self.han = 0
        self.fu = 0

    def isSequence(meld):
        if len(meld)==3 and int(meld[0][1])+1==int(meld[1][1]) and int(meld[1][1])+1==int(meld[2][1]):
            return True
        return False

    def score(self):
        cYaku = self.yaku.copy()
        if self.open:
            cYaku = [x for x in cYaku if x not in ['riichi', 'menzentsumo', 'pinfu', 'iipeikou', 'ryanpeikou', 'chiitoitsu']]

        while len(cYaku)!=0:
            currentYaku = cYaku.pop(0)
            getattr(self, currentYaku)(cYaku)
                

    def riichi(self, yaku):
        if riichi:
            self.han +=1
            self.achievedYaku.append('Riichi')
            return True
        return False
        
    def menzentsumo(self, yaku):
        if not self.open and self.tsuron[0] == 'tsumo':
            self.han+=1
            self.achievedYaku.append('Menzen Tsumo')
            return True
        return False
    
    # need to check where the double is and if the winning tile is a side wait on each meld.
    def pinfu(self, yaku):
        for meld in self.hand: #checks if the hand contains anything that will eliminate it from pinfu
            if len(meld)==2 and meld[1]==self.tsuron[1]: #double check
                return False
            elif not isSequence(meld):
                return False
            elif tsuron[1] in meld and meld.index(tsuron[1])==1:
                return False
        self.han +=1
        self.achievedYaku.append('Pinfu')
        # Remove all yaku which cannot be achieved if pinfu is achieved
        yaku[:] = [x for x in yaku if x not in ['chiitoitsu', 'yakuhai','shousangen', 'daisangen', 'shousuushi', 'daisuushi', 'honroutou', 'chinroutou', 'tsuuiisou', 'toitoi', 'sanankou', 'suuankou', 'sankantsu', 'suukantsu', 'sanshokudoukou', 'honitsu','ryuuiisou', 'chuurenpoutou']]
        return True

    def iipeikou(self, yaku): 
        for meld in self.hand:
            if self.hand.count(meld) == 2:
                self.han += 1
                self.achievedYaku.append('Iipeikou')
                ryanpeikou()
                return True
        return False

    def ryanpeikou(self, yaku):
        firstPair = None
        for meld in self.hand:
            if firstPair == None and self.hand.count(meld) == 2:
                firstPair = meld
            elif not meld == firstPair and self.hand.count(meld) == 2:
                # ryanpeikou found
                if 'Iipeikou' in self.achievedYaku: # Case where Iipeikou calls Ryanpeikou or iipeikou is added from somewhere
                    self.achievedYaku.remove('Iipeikou')
                    self.han += 2
                else:
                    self.han += 3
                self.achievedYaku.append('Ryanpeikou')
                return True
        return False


    def chiitoitsu(self, yaku): # the current format cannot deal with chiitoitsu here
        return

    def yakuhai(self,yaku):
        return
    
    def shousangen(self, yaku):

        return

    def daisangen(self, yaku):

