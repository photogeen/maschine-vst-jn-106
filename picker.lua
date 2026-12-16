local JNBanks={"60 A","60 B","106 A","106 B"}
local JNNames=PRESET_NAMES
local function jnIndex(params,i)
    return number(params[i],i==1 and 3 or 63)
end
function PanelPage:jnHide()
    self.JNCap=nil
    self.JNHeld=nil
    self.JNLast=nil
    self.JNDelta=0
    if self.JNWidgets then for _,w in pairs(self.JNWidgets) do w:setVisible(false) end end
end
function PanelPage:jnDraw()
    if not self.JNCap then return end
    if self.Panel~="jn106p1" or (not self.JNHeld and self.Ticks>=self.JNUntil) then self:jnHide() return end
    local params=self.ParameterHandler.Parameters
    local bank=jnIndex(params,1)
    local idx=jnIndex(params,self.JNCap)
    local key=self.JNCap.."/"..bank.."/"..idx
    if key==self.JNLast then return end
    self.JNLast=key
    if not self.JNWidgets then
        self.JNWidgets={}
        local function label(id,style,x,y)
            local w=NI.GUI.insertLabel(self.Screen.ScreenLeft,"JNPicker"..id)
            w:style("",style)
            w:setNoAlign(true)
            w:setPos(x,HEAD_HEIGHT+y)
            self.JNWidgets[id]=w
        end
        label("BG","JNPicker",0,0)
        label("Title","JNTitle",121,6)
        for j=1,7 do label(j,j==4 and "JNCurrent" or "JNRow",19,45+(j-1)*26) end
    end
    local w=self.JNWidgets
    local isBank=self.JNCap==1
    w.Title:setText(isBank and "BANK SELECT" or ("PATCH    /    "..JNBanks[bank+1].."     "..(idx+1).." / 64"))
    for j=1,7 do
        local n=idx+j-4
        local text=""
        if isBank then
            if JNBanks[n+1] then text="JUNO-"..JNBanks[n+1].."     /     64 PATCHES" end
        elseif n>=0 and n<64 then text=JNNames[bank*64+n+1] end
        w[j]:setText(text)
    end
    for _,widget in pairs(w) do widget:setVisible(true) end
end
function PanelPage:jnOpen(i,down)
    if i~=self.JNCap then self.JNDelta=0 self.JNHeld=nil end
    self.JNCap=i
    self.JNHeld=down or self.JNHeld
    self.JNUntil=self.Ticks+35
    self:jnDraw()
end
function PanelPage:jnFollow()
    local f=self.JNTarget
    if not f then return end
    if self.Panel~="jn106p1" or f.slot~=NI.DATA.StateHelper.getFocusSlot(App) then self.JNTarget=nil return end
    local params=self.ParameterHandler.Parameters
    local p=params[f.i]
    local pos=jnIndex(params,f.i)
    if pos==f.target or f.tries>=24 then self.JNTarget=nil return end
    local dist=f.target-pos
    local sign=dist>0 and 1 or -1
    local ticks=f.i==1 and 5 or 1
    if f.last and f.last==pos then ticks=math.min(f.i==1 and 6 or 2,f.ticks+1) end
    f.tries=f.tries+1
    f.ticks=ticks
    f.last=pos
    move(p,sign*ticks,f.i==2,true)
end
function PanelPage:jnTurn(i,inc)
    self:jnOpen(i,false)
    local step=(i==1 and .04 or .10)*(self.Controller:getShiftPressed() and 2 or 1)
    if self.JNDelta*inc<0 then self.JNDelta=0 end
    self.JNDelta=self.JNDelta+inc
    if math.abs(self.JNDelta)+1e-7<step then return end
    local dir=self.JNDelta>0 and 1 or -1
    self.JNDelta=dir*(math.abs(self.JNDelta)%step)
    local pos=jnIndex(self.ParameterHandler.Parameters,i)
    if self.JNTarget and self.JNTarget.i==i then pos=self.JNTarget.target end
    local target=math.max(0,math.min(i==1 and 3 or 63,pos+dir))
    self.JNTarget={target=target,i=i,tries=0,slot=NI.DATA.StateHelper.getFocusSlot(App)}
    self:jnFollow()
    self:jnDraw()
end
