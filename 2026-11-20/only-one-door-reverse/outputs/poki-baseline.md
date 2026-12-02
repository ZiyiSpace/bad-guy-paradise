# Poki 版本逐关对照

用户指定的基准为 [Poki《Level Devil》](https://poki.com/zh/g/level-devil)。2026-11-24 实际页面加载的游戏 ID 为 `13acae8c-ec6a-4823-b1a2-8ea20cea56e7`，构建 ID 为 `1cadebb3-d6cc-49ba-872b-a78291c7b895`。后续以该网页主线的实际机关为准。旧稿中的移动端、下载站与录播仅作辅助证据。

原作通过网页正常操作采集，使用方向键移动及跳跃键；第五门补充了可见Canvas的DOM KeyboardEvent批量输入，以避免跨工具调用的按键时差。直接资源地址返回了 Cloudflare 403，未继续请求受阻地址；未提取或复制原作代码、美术和音频。网页主线仍可进入。

| 小关 | 原作可见机关 | 当前复刻修正 | 验收范围 |
| --- | --- | --- | --- |
| 1-1-1 | 门前突然开窄坑，靠近坑边起跳 | 坑宽从 90 改为画面测得的约 36；修正出生、门与地面位置 | 原作失败及成功已观察；复刻浏览器通过 |
| 1-1-2 | 跳过第一坑后，再开门前第二坑 | 两个坑分别按位置触发，保留中间落脚地面 | 原作成功已观察；复刻两次跳跃通过 |
| 1-1-3 | 可见坑向玩家方向左移，门始终可见 | 移动缺口，不再用右移桥和闪烁门替代 | 原作失败及成功已观察；复刻浏览器通过 |
| 1-1-4 | 起点附近先开小坑，后续地板继续向门方向缺失 | 连续扩张缺口，不再用三块坍塌台与额外末坑替代 | 原作失败及成功已观察；立即跳过首坑并持续跑；复刻浏览器通过 |
| 1-1-5 | 初始平地，左侧大坑不断向右扩大并停止；门前另开小坑 | 删除高台和台阶，改为连续吞地与独立末坑 | 原作两种失败及成功已观察；原作进门后返回地图；复刻浏览器通过 |
| 1-2-1 | 右上平台出发，落到下层左走；第二组刺左移一格 | 重建上下层、两组窄刺及第二组移动 | 原作失败、过门与后继关已观察；复刻浏览器通过 |
| 1-2-2 | 中刺向玩家后退，末刺向右挪走 | 重建三组窄刺，删除无依据的自动往返 | 原作后退刺导致死亡及正确路线已观察；复刻浏览器通过 |
| 1-2-3 | 从中柱顶落下，后刺追来，柱底不能正常起跳 | 必须沿低通道撤到柱外，跨过追刺再回右门 | 原作失败、撤退、跨刺与过门已观察；复刻浏览器通过 |
| 1-2-4 | 五级阶梯谷；连续刺波从后方追上阶梯 | 重建36格台阶和沿地形逐段扩展的长刺 | 原作卡阶梯后等待会死，连续跳阶梯可过门；复刻浏览器通过 |
| 1-2-5 | 低顶长通道；右侧凹槽避开向右扫来的短刺，再向左跑赢第二刺波 | 删除连续四跳，恢复凹槽、反向避险和两个不同刺波 | 原作避险与过门返回地图已观察；复刻原生方向键/W与浏览器套件通过 |
| 1-3-1 | 过窄坑后埋柱出现，向坑扫来再沉下 | 退回坑左侧，等柱沉下再向右跨坑 | 原作等待失败、退回和过门已观察；复刻路线与重开通过 |
| 1-3-2 | 门前开坑，身后柱升起并向右追来 | 持续跑向右，从新坑左沿起跳 | 原作等待失败及过门已观察；复刻追柱、路线与重开通过 |
| 1-3-3 | 出生柱升起并横扫到末坑边，停下后可站立 | 先跳过扫柱，再上柱顶二次起跳跨坑 | 原作左坑失败、借柱和过门已观察；复刻无输入等待、借柱及重开通过 |
| 1-3-4 | 身后柱载人过大坑，出生地消失，右门台向左伸 | 短向左跳回柱上，随柱前进后跳向门台 | 原作等待失败、载人及过门已观察；复刻载人、错误方向和重开通过 |
| 1-3-5 | 右墙压来，坑左柱先升后沉，坑右留窄地 | 到窄地等柱沉下，靠近坑沿向左跳 | 原作盲走失败、等待及回地图已观察；复刻原生键盘与浏览器套件通过 |
| 1-4-1 | 圆点可收集；末点移回新坑上方，坑内新增三点 | 跳过窄坑，留下竖列圆点直接进门 | 原作失败、剩四点过门及后继关已观察；复刻浏览器及原生键盘过门通过 |
| 1-4-2 | 圆点排承重，末两颗接近时消失 | 先跳上圆点桥，再提前跳过消失的两颗 | 原作普通走法失败及过门已观察；复刻浏览器通过 |
| 1-4-3 | 高点取代同列低点，收集高点会让中段整块掉落 | 沿地面跑，留下高点直接过门 | 原作跳高点失败及过门已观察；复刻掉落分支与浏览器通过 |
| 1-4-4 | 三处稀疏落脚，最后一个圆点向右移 | 前两次短跳，第三次从第二处右沿跳得更远 | 原作短跳落空、右移和过门已观察；复刻浏览器通过 |
| 1-4-5 | 四组阶梯；圆点变成致死物并向右追击，后方七点竖列封路 | 重建36格阶梯、六个初始圆点、加速移动和七点竖列；末组低台暂避后登高，再落入门底 | 原作门内动画与完成地图已观察；复刻路线、错误分支、重开和可见浏览器通过 |
| 1-5-1 | 左右输入反转。出生与门同在柱顶；按右向左走会从柱边掉落，按左向右走即可过门。 | 旧稿从低地出发并跨额外坑、跳到柱顶，改变了短路上的操作误判。 | 原作失败与过门、复刻可见浏览器通过；精确参数仍未标定 |
| 1-5-2 | 按右向左走。靠近右侧第一组地刺时，它向右挪36至714..750，迎着人物；其余三组保持原位。 | 旧稿为整宽地面和四个52宽大刺，没有第一组向人滑动。 | 原作失败与过门、复刻可见浏览器通过；精确参数仍未标定 |
| 1-5-3 | 按左向右走。跳跃键控制整组地刺快速向上往返，人物保持在地面；长按不会使地刺永久悬空。推进到第三刺附近，门前第四刺出现，并共用整组位移。 | 旧稿把人物跳跃与三组隐藏刺代替了控刺往返，缺少门前新增刺。 | 原作失败与过门、复刻可见浏览器通过；精确参数仍未标定 |
| 1-5-4 | 本关恢复正常左右控制；人物迅速竖直上冲，撞到顶面后下降。边上冲边向右跑会撞到顶刺，不能沿用之前的普通跳跃或反向输入。 | 旧稿保持反向控制，用普通跳跃、错误顶刺范围和大地刺近似，遗漏出生低顶与下降横移。 | 原作失败与过门、复刻可见浏览器通过；精确参数仍未标定 |
| 1-5-5 | 开始按左向右走。第一、二、三段跨越后，横向输入依次变回正常、反向、正常，继续用旧键会倒退落坑。偏移起跳实验显示变化可发生在空中；原地起跳没有观察到同样变化。第四条缝之后不会再反转：左键会退回坑，右键继续到门。 | 旧稿仅四台、全程固定反向控制，缺少三次方向变化；首次重建又误加第四次反转，已被最终平台左右输入实测否定。 | 原作失败与过门、复刻可见浏览器通过；精确参数仍未标定 |
| 1-6-1 | 初始左台伸出108宽薄舌。走上去后薄舌右移、携带玩家，松开方向键仍移动；最终左边缘到750，与右台接合。 | 旧稿是自动往返的普通平台；实际需要先走上薄舌，松键后继续载人直到右台。 | 原作过门、复刻浏览器及反例通过；精确参数待标定 |
| 1-6-2 | 出生后静置不移动。开始方向操作后整组薄台先向左运动并载人，随后折返向右；折返阶段薄台逐渐变窄。连续画面中间隙随整列位移周期变化。 | 旧稿用上下升降台代替了整列向左载人、折返向右与逐渐缩窄。 | 原作过门、复刻浏览器及反例通过；精确参数待标定 |
| 1-6-3 | 跳落中间低台后，新薄台从右、左、右、左、右轮流横移进来，叠高五层，每层36。新台侧面会把人物挤下去；最高层到252后整个叠台下沉。 | 旧稿只有升降台与固定小台，漏掉左右轮流横移叠台、侧面挤落与末层整塔下沉。 | 原作过门、复刻浏览器及反例通过；精确参数待标定 |
| 1-6-4 | 开始操作后五块窄台消失，然后从左向右依次重现，后方用过的台还会消失。台的重现有宽度变化。当前过门路线中在第四台及末台分别停留，末台保持可见。 | 旧稿只有三块宽台上下微移；实际五块窄台先消失、再依次重现，身后台再消失。 | 原作过门、复刻浏览器及反例通过；精确参数待标定 |
| 1-6-5 | 逐级上跳时已经过的阶梯下沉。642..714的倒数第二台向上升至144，714..786的末台下沉；按常规继续跳到末台会掉下去。 | 旧稿是普通六级固定阶梯；实际倒数第二台升至门高，末台下沉，常规续跳失败。 | 原作过门、复刻浏览器及反例通过；精确参数待标定 |
| 1-7-1 | 向左经过上层弹簧后，上层左侧冒刺；下层前两块弹簧弹起时，前方地刺出现。第三块下层弹簧上方出现顶刺，照前两块的方式直接跑过去会被顶刺杀死。 | 旧稿只有宽弹板跨坑，漏掉两层出生区、踩弹簧后冒刺与末弹簧顶刺陷阱。 | 原作及复刻过门，失败分支通过；精确参数待标定 |
| 1-7-2 | 第一槽出现弹簧托起玩家。第二槽没有救命弹簧，接近时槽后地刺消失。第三槽也有弹簧，但右侧刺变宽，左侧另升起一块弹簧；从槽直接向右弹会落刺。 | 旧稿三个槽都有普通弹板，漏掉第二槽空、第三槽扩刺和回弹到升高弹簧。 | 原作及复刻过门，失败分支通过；精确参数待标定 |
| 1-7-3 | 落入刺坑时有弹簧接住。弹簧随进程向右移动；人物全速向右会跑过下一次落脚点。画面中基座和弹簧横线可以分离，追踪旧基座也会失去弹簧。 | 旧稿用三块固定踏点代替单块移动弹簧，且未实现横线继续右行、基座中途左退。 | 原作及复刻过门，失败分支通过；精确参数待标定 |
| 1-7-4 | 出生点下方的第一弹簧由102退到66。下落时向左追上，弹簧压下时及时向右可上第一阶；中间两块弹簧送上第二、第三阶。最高阶初始没有弹簧，走近末端才出现750位置弹簧和714..822顶刺，盲走被弹起撞死。 | 旧稿只有一次高跳到门，漏掉出生弹簧左退、三阶上升及最高阶新弹簧和顶刺。 | 原作及复刻过门，失败分支通过；精确参数待标定 |
| 1-7-5 | 起步跨入大坑时四弹簧整体右挪36；往后的路线中整组又左挪、右挪、右挪。过早追下一块会落空。当前轨迹末尾四基座从初始位置各右移72，最后基座678..714接到右台。 | 旧稿是两块宽板接门台，漏掉四块窄弹簧整组右、左、右、右错位和稳定后换落点。 | 原作及复刻过门，失败分支通过；精确参数待标定 |
| 1-8-1 | entry192/234 to first center platform via air spawn around438/72; entry552/234 to air spawn around690/72; a new shaft606..642 removes spikes and exposes portal624/486 | 旧稿两次固定传送直接进门，漏掉刺坑底部新窄缝与回头落井。 | 原作与复刻过门；精确参数/缺失分支待标定 |
| 1-8-2 | first210/378 moves right after use, stops near506/378; first use -> spawn438/79 on second platform, second use ->654/79 on third; middle480/270 flees downward after approach; third695/378 moves forward to767/378 and sends870/187 onto right shelf | 旧稿上下两点直接连通，漏掉第一个移动点的两次使用、中点下逃及末点前移。 | 原作与复刻过门；精确参数/缺失分支待标定 |
| 1-8-3 | lower156/378 -> air spawn in fatal left shaft~562/72; upper264/306 moves left to84/306; new pit138..174 cuts upper ledge; upper portal -> spawn656/79 on middle ledge; final695/378 shifts +36 to731/378 ->872/259 on right shelf | 旧稿只从竖井送到门台，漏掉致死下点、两级跳台、左移上点及新坑。 | 原作与复刻过门；精确参数/缺失分支待标定 |
| 1-8-4 | single upper portal starts138/227, then advances by72 per use through210,282,354,426,498,570; successive air arrivals roughly43,115,187,259,331,403 at223; sixth falls onto lower pad; lower return portal sends~729/223; pixel recheck of arrival29/69/110/149/189: floor starts30/102/174/247/318, lower pad absent/31..102/102..174/174..246/247..318; final floor462 and pad390..462 | 旧稿只有一次传送，漏掉六次后退、上下台同步移位与左跳返回。 | 原作与复刻过门；精确参数/缺失分支待标定 |
| 1-8-5 | initial120/342,192/414,336/414,480/414,696/414,840/414; second192 sends405/43 to first block; right480 sends403/43 back to same block; left336 sends762/43 to second block; left696 sends player into final vertical840/414 path before exit; roaming upper portal changes positions across sequence; visible full-route trace: roaming trap120->480 after start; shifts to336 on first departure; right480 use sends trap to696; second-block departure shifts it toward840; last-left use sends it left offscreen at observed~960px/s; final air arrival first visible near830/187 | 旧稿只用一个点到宽台，漏掉窄方台、右左右次序、入口消失与移动诱饵死亡。 | 原作与复刻过门；精确参数/缺失分支待标定 |
| 1-9-1 | 左下按钮逐渐拉长角色。须立即回身穿过低顶刺区，在中段跳碰顶按钮变矮，穿过柱下窄道；末段按钮再拉长并变窄，须在头部碰右上侧刺以前抵达出口。 | 旧稿仅踩板变矮向右走，漏掉两次抢时间拉长、碰顶缩矮及真实低顶/悬柱。 | 原作与复刻过门；精确参数仍待标定 |
| 1-9-2 | 左下按钮整体放大，跳碰左顶按钮后缩成极小角色并改写地面。跨两条窄坑到右按钮，变大过程中立即回跳到新出现的中间按钮，恢复普通尺寸，再跨末坑过门。 | 旧稿只有矮洞和普通坑，漏掉整体放大、顶按钮、极小尺寸、地面改写与右放大后回踩。 | 原作与复刻过门；精确参数仍待标定 |
| 1-9-3 | 先变窄爬阶梯，从侧刺与立墙之间下降。落到下地面后马上向左跳，避开回程突然开的坑；踩左下按钮变宽，继续按跳跃穿过三根弹跳横线，末台按钮恢复宽度再过门。 | 旧稿普通矮洞踏点，漏掉侧刺窄井、回程开坑、加宽与三根需跳输入的弹跳横线。 | 原作与复刻过门；精确参数仍待标定 |
| 1-9-4 | 左下按钮慢慢加宽，向右连续跳阶梯；右端按钮再加宽到可跨回左侧长台。须继续跳上左长台，然后一直向左进入门；下地面和阶梯随后长刺。 | 旧稿直线向右，门和阶梯方向错误，漏掉两次加宽、向左跳回长台及身后长刺。 | 原作与复刻过门；精确参数仍待标定 |
| 1-9-5 | 左按钮缩小后开18宽的下降井。下房间中、左、右三个顶按钮逐次出现并改变宽高；中按钮之后两侧长刺，不能跑到墙边。右按钮恢复普通尺寸、打开另一口上升井并出现弹跳横线，跳回上层门。 | 旧稿移门和两块地板，漏掉小井、中左右三个顶按钮、侧刺与上井弹回。 | 原作与复刻过门；精确参数仍待标定 |
| 1-10-1 | 门向右逃两次，原位置各留地刺；随后短暂消失再回到左边，玩家折返跨刺，首刺在回程向左追来。 | 旧稿右起点追左移门、整屏地面和三组常驻刺；漏掉两次向右逃门、旧门口出刺、短暂消失后回左及回程追刺。 | 原作及复刻过门；参数仍需标定 |
| 1-10-2 | 从右侧起步，逐个跳过左侧长刺上的承载门顶；踩到最左门后右侧真门出现，整排踏脚门缓慢下沉，必须及时沿门顶跳回右侧。 | 旧稿在平地放三扇碰触即死假门，向右直接进门；没有长刺上的承载门顶、逐门显现、最左端触发出口与整排门下沉返程。 | 原作和本地过门；参数待标定 |
| 1-10-3 | 上层连续四次蛇形折返，门从底部偏左缓慢移到右侧长刺上；下到最后一层后，追门路线中间另冒短刺。 | 旧稿只有两段高低平地和底部附近逃门，没有四次蛇形折返、全程缓慢右移的门、底层突现短刺和长刺上的空中进门。 | 原作/本地过门；过渡和参数待核 |
| 1-10-4 | 从左侧高台掉到门顶后自动弹起；门与下方36宽底座一起右移，沿门顶连续自动弹跳，末段旧底座下坠，右岸出现新门。 | 旧稿是三级台阶与横向往返空中门，缺少门顶自动弹跳、同步移动底座、末段下坠和右岸新门。 | 原作/本地过门；过渡与参数待核 |
| 1-10-5 | 角色留在左端，左右和跳键转而控制门；让门左行跳过中央地刺，回到角色才过关。 | 旧稿让角色跑到220触发门自动靠近，并留大坑；没有控制对象转成门、门跳刺及门自身碰刺/掉落死亡。 | 原作/本地过门；过渡与参数待核 |
| 1-11-1 | A radius-about-18 saw is half embedded in the floor and moves horizontally even while the player is stationary.；Observed turning centers are approximately 282 and 678; these are bounds, not a verified spawn phase.；After the player crosses it, it stops near the crossing position. In the successful sample its visible left edge is about 500, center about 518.；It later grows to radius about 38 and chases right. Player can outrun this chase and enter the exit. | 旧稿是两个固定圆锯，位置、数量与越过后的停顿变大追击均不符。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-11-2 | Small saw oscillates in a narrow interval. Observed visible left-edge limits 300 and 408 imply center limits about 318 and 426.；Jumping too early as the saw retreats fails; jumping near its left reversal also lets it catch the landing.；Successful first crossing: wait near x264, run when saw's visible left edge approaches394 moving right, jump near x298.；After crossing, saw stops. Successful sample freezes at visible x330, center about348.；Further right movement releases a much faster rear charge. In the sampled route movement begins between player samples x556 and x560.；Jump over the rear charge when the gap behind the player is about85. The saw passes ahead.；The saw stops farther right and grows after the player enters the exit. The successor is the third stage. | 旧稿是三个固定圆锯，缺窄往返、第一次越过停住和高速背后冲刺。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-11-3 | Center saw initially grows from a small radius to about64.；Approaching around x330 makes it shrink to about18. It stays small long enough for a deliberate jump.；Waiting beside it eventually fails: it grows much larger, to about133 in the continuous successful sample, and later moves left.；Successful route: jump first36-wide gap near x108; approach x328 and wait for shrink; run and jump near x427 across the small saw; continue and jump the exit gap near x757; enter the right door.；Stable later progress confirms the next maze is stage4, not a hidden continuation of stage3. | 旧稿是两个大坑加末锯，缺中部近身缩小、暴长与左移。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-11-4 | Two radius-about28 saws start embedded in opposite shaft walls at y144 and y342. They remain fixed while the player is idle.；Entering and descending switches the shaft threats. Successful descent uses the right side for the upper saw, then moves left after player y204 for the lower saw.；The thin segmented bars can be climbed in36-unit steps, with repeated separate jump presses.；A saw emerges at the right ladder near its top. Turn left as soon as reaching the middle corridor rather than pausing or continuing to jump.；Climb the second ladder and move right through the upper corridor. A wall saw appears there after the descent.；A final small floor saw around x714 appears in the exit room. Jump immediately after landing near x666 before crossing it.；The complete ready-gated route ends with five filled cells and the fifth-stage room.；右梯伏击锯在y342露出后向上逼近；失败图中圆心约y296，立即左转可逃。上层落井后的左墙锯圆心约606/180。 | 旧稿是宽台阶，缺三层蛇形窄廊、换边下井、横条爬梯及三处伏击。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-11-5 | Ordinary rightward running falls into the large central void. The upper left edge x0 is blocked; it does not wrap.；Large radius-about38 wheels appear after progressing to the edge. At least three separate centers were observed at y162, y234, and y450.；The first upper wheel is a moving support. Jumping onto it and releasing every key leaves the player carried at top y97.；Upper wheel moves right, turns at the right side, then returns left at the same height. It does not turn downward.；Another wheel crosses leftward at y234; a later lower support moves right at y450. A combined bounding box/centroid wrongly merged separate wheels in the initial probe.；Successful solution: approach edge and stop near x190; wait for upper wheel's clipped visible centroid around112 then jump; ride upper wheel through its reversal; when the lower wheel is about60..110 pixels left of the rider, briefly step right off the returning upper wheel for3 sampled frames, then release input.；The player falls onto the lower wheel at y385 and is carried right. Near x795, move right toward the lower exit. The complete sample reaches the world map with the next door selected. | 旧稿用一块往返矩形台，缺上下三排独立圆轮与上轮折返时换乘下轮。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-12-1 | No intermediate platforms: repeated flaps must cross the entire open pit.；Near the exit the complete exit platform and door rise 108 pixels. Flying toward the initial height misses the platform.；Successful trial raises its flight before the right platform and enters the raised door. | 旧稿是三块上升台和两次空中跳，缺全空飞行和门台抬高。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-12-2 | Fly right to the middle block's left-facing button; contact reverses the bird and reveals the left lower button.；Return low enough to pass beneath the spawn column, then contact the left button.；Left button retracts the spawn column to the left platform height and reveals the right upper button.；Fly right at the upper button's height, reverse there, then return to the left door above the retracted column. | 旧稿只有左右大平台，缺三按钮转向和出生柱回缩。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-12-3 | Bird initially flies left away from the door on its spawn platform; the platform shrinks to the door base.；Contact the left button to reverse toward the right door.；After the turn, ceiling and floor spike bands gradually squeeze the flight corridor inward.；Horizontal and visible vertical displacement decrease gradually during the return; observed late horizontal samples are about 1.6 pixels versus initial 5.；Near the door it shifts one cell right, 786 to 822. Keep flapping to its shifted location instead of dropping before it. | 旧稿是地面三段刺，缺起飞向左、返程渐慢、上下内收刺和移门。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-12-4 | Fly through seven fixed 72-pixel gaps with sharply alternating vertical positions.；Near the right end, the exit swaps to the left spawn platform and a top-facing button appears on the old right door base.；Touch the right button to reverse; traverse all seven pipes in reverse to enter the left door.；Ordinary pipe contact stalls flight rather than immediately killing the bird; choosing a gap in the wrong travel direction can leave it stuck. | 旧稿是上升台阶，缺七管去返程和门换到左边。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-12-5 | Start at the bottom left and fly to the lower right button; alternate right/left contacts to climb.；Buttons are activated in sequence and consumed buttons shrink to small protrusions.；The left middle block rises from 324 to 288 during this sequence.；The final right upper button rises with its block to y108 and then moves left toward the approaching player; reversal occurs near x714 instead of the right boundary.；After that last contact, return left high enough to enter the upper door and return to the map.；Visible final-return records 906-915 show bird x65/y97 through x22/y78 inside the upper wall-colored area; treating the full colored rectangle as solid blocks the verified route. | 旧稿是从右下向左上走台阶，缺自动飞行、五按钮折返、升块和迎面移动按钮。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-13-1 | Jump changes vertical gravity rather than applying the previous replica's fixed-position gravity event.；Walking without flipping falls through the first floor gap.；Floor block 426..534 descends/disappears after being used; screenshots capture its top leaving y360 before the whole block vanishes.；Approaching/contacting the final ceiling stub makes it move left and push the player toward the ceiling gap; at controlled-route frame180 its visible interval is740..774 rather than822..856.；An airborne jump before the final ceiling is not immediately accepted. That trial reaches the underside of the stub at y72, crosses to the right ceiling, and survives there; a further grounded flip drops into the exit. | 旧稿一整块地面和顶面，只在x360自动翻重力，缺多段翻转、沉台和末块横推。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-13-2 | The second lower ceiling extension shrinks from246..354 to282..318, and the continuous top ceiling is withdrawn.；Later the right ceiling disappears while a floor pit opens at714..786.；Stopping the last downward route at x760 falls into that new pit.；Dropping after stopping at ceiling x708 reaches the footing near x805 but cannot climb the last post.；Running along the fourth ceiling to x714 and flipping while preserving rightward speed clears the last post: successful trial frames39..46 show landing at y259 on the post and walking/falling into the door.；Final-edge visible descent rises briefly before dropping. Comparing ordinary local input with no impulse and 565/800/880/1120 selects 800; the source collision/grace remains provisional. | 旧稿是三段地面和顶面刺，缺四个下伸顶台、五柱、缩顶和门前坑。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-13-3 | The final upper platform descends and carries the upside-down player.；The door/base also rises continuously after the final approach/contact; sampled grey door pixels move y365 atframe140 to355 at160,303 at180,257 at200,210 at220,121 at260 and32 at300 in the ride-down trial.；Jumping from that last platform changes gravity to the right; the body rotates to a roughly25x20 running silhouette, then accelerates right.；An early rightward launch misses above the rising door, and a late launch at player y287 misses below it.；Launching with the player near y228 while releasing left/right intercepts the moving door; the successor visibly has four filled progress squares. | 旧稿固定位置上下自动翻转，缺悬空交错台、承载下降、门升高和横向重力。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-13-4 | First jump flips upward, enabling travel beneath the middle upper block, out its left end, and onto the upper-left block.；A concealed toothed block at x210..246 extends below the upper-left block, later descends to the left ledge; aiming x202 can hit it, x166/174 avoids that observed failure.；Upper-left -> left ledge -> upper-left works with vertical flips; trying to flip from black-player x168 at the ledge edge had no effect, whereas moving to x135 before flipping succeeded.；The left wall round object visibly shrinks during the leftward rising path, and new center/right ceiling pieces appear later. Causality and exact activation still need verification.；Wide HUD exclusion erroneously labelled the live black player at x35/y36 as missing. With hudOnlyProgress enabled the visible black player is10x29.；Moving right from that leftmost ceiling reaches a visible gap at66..138 and falls upward into a failure. Earlier native W/Space/ArrowUp trials did not reverse gravity, but a fresh DOM W edge after a350ms grounded wait does reverse it; the prior absence of response is not a source mechanic.；The complete route returns from the leftmost ceiling down to the left ledge, flips back to the original upper-left ceiling, then crosses via the middle platform and the newly visible center/right ceilings.；After the center-ceiling approach, the round/short center piece extends into a toothed block beneath the ceiling. The successful sequence avoids the descending blocks and reaches the right door.；The complete-route exit is independently confirmed by the new fifth-stage layout and five filled progress squares. | 旧稿是平地顶面两组刺，缺中央双层出生、左墙触发、新顶台和下降齿块。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-13-5 | The six half-embedded wheels are lethal; alternating floor/ceiling flips clears them. An early first downward launch lands on the lower wheel264 and dies.；A hole opens through the right ceiling. Ascending atx891 misses the ceiling and dies above it; ascending nearerx834 reaches the remaining solid ceiling aty72.；In the upper corridor a large saw moves from right to left, catching a return route with waits. Continuous left movement and early upward flips before the floor posts can stay ahead.；A concealed pit opens at102..174 in the upper floor, down toy252. Dropping from the last ceiling nearx179 falls into it and leaves the player blocked below the door.；Dropping too late nearx110 loses the pursuit margin. The successful current route flips nearx145 while preserving leftward movement and reaches the door left of the pit.；The successful route is confirmed independently by the completed map with the next door highlighted and press-space prompt; the map also shows the current menu labels Editor Beta and Infinite Levels. | 旧稿只右走再左返且有一个锯，缺双廊六轮、右顶开洞、上廊追锯与门前坑。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-14-1 | The lower center spike appears during rightward approach.；The right floor bar automatically launches the player upward; turning left only near the apex misses the upper platform.；On the upper return, a second hidden spike appears at x534, then the x426..462 section opens.；A third hidden spike appears immediately before the left door. | 旧稿直接上层出生，只有塌块与一刺，缺弹起、三刺和暗洞。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-14-2 | Approaching the center reveals two side columns and a lethal center spike.；Land on the left side column, jump toward x414 and return left; the side columns sink, and a new left floating platform appears and rises.；The left lift's three moving saws require a sideways hop away from the platform and a return after they descend.；Two right lifts rise in succession. The working route crosses the first and lands on the second.；The second right lift shrinks away. Jump upward before steering right, otherwise the doorway platform's underside stops the jump. | 旧稿普通上坡台阶，缺隐藏双柱、升台三锯、两次右升台和缩台。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-14-3 | The upper center button opens the upper platform's left end and creates a large horizontal saw; movement also becomes visibly slower.；Immediate retreat near x466 reaches the opening; continuing right or delaying retreat until x489 fails.；The middle center button reveals the spike at x642; it does not open the second left exit.；The middle right button opens the middle left exit. The middle spike is absent in the return evidence.；After the second left drop, the lower center button creates a large saw advancing right from the left. The player can continue right to the door. | 旧稿三层往右落，缺按钮减速、追锯、右端开洞和逐层折返。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-14-4 | The player falls very slowly and moves across the room quickly.；The buttons appear in order on the right wall, left wall, right wall, and right wall again lower down.；Presses successively reduce the giant saw, reveal a small central bottom support around the already visible center door.；After the fourth right button, steer back over the center and descend into the door. | 旧稿平地等待计时缩锯，缺慢落高速横移和右左右右四按钮。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-14-5 | The apparent nearby exit cannot be reached by the observed early or edge short jumps.；Five short leftward jumps down the stairs reach the leftmost block; sprite-center tracking avoids confusing the running animation's left edge with the physical position.；The right starting column descends and the lower raft A moves left at y396. The stairs later sink, dropping the waiting player onto raft A.；A separate lift B rises from below at x102, overtakes raft A and carries the player up. The lower raft does not itself turn upward.；While riding lift B, jump right at approximately player y125 and stop around x244 to land on the approaching middle raft C at y252.；Raft C keeps moving left out of the room. Leave its moving support and maintain approximately x164 so the player drops onto the second lift D coming from below.；Lift D stops at y72. Wait until final raft E, entering from the left at y108, has exposed a right overhang beyond x210; jumping right earlier falls into empty space.；Jump right onto raft E, ride without input, then move right at approximately player x762 and drop into the door. The original door visibly turns striped, and the independent map shows Movement completed and the next door selected. | 旧稿普通上坡台阶，缺五跳下阶及A/B/C/D/E五台换乘。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-15-1 | Leaving the tiny starting support falls through the bottom and resumes from the top.；Moving through the right boundary wraps to the left side of the full-height central column.；Approaching the left door swaps it to the right side and raises spikes on the former left support.；Retreat immediately, wrap through the left boundary back to the right, align with the new door and fall onto its support. | 旧稿连续地板、一根柱、横绕屏和单次冒刺，缺无地板双轴循环及门换位。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-15-2 | Leave the cage to the left, descend and use repeated vertical screen wraps.；The cage roof becomes spiked and a moving row of five saws enters from the left below the doorway.；The recorded successful route stops around visible x134 between saws, waits for a vertical wrap, then moves left to about x42 and lands on the door base.；The direct continuous-left route collides with the leftmost saw. | 旧稿连续地板中央柱与门前刺，缺右笼、升锯、横移五锯和左门落台。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-15-3 | Rightward movement is blocked by the birth cage; exit through the left window and wrap into the right-side window.；Cross the floating-platform area with vertical wraps and align around x338 over the last safe platform at x318.；The observed traversal opens the birth-cage partition and reveals spikes on three other platforms; the precise trigger still needs separation from time and approach position.；Land on the last safe platform, return right, wrap through the right window to the left window, then walk through the opened cage into the door.；Continuing left beneath the door or waiting in the final gap hits a newly revealed wide spiked trap below it. | 旧稿连续地板和中央柱，缺出生笼、四平台、回安全台开笼与下方宽刺。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-15-4 | Leave the first support, align left and wrap vertically to press the first button.；Cross the opened first column's lower gap, then wrap vertically to the second room's top.；Walk off the top ledge to the right, return left over the middle ledge's button, and leave that ledge on its left to reach the lower ledge before crossing column two.；In room three, leave the top to the right, return left off the middle ledge and land on the lower ledge; walk right across the third button, then descend through column three.；In room four, leave the top to the right, return left across the fourth middle-ledged button, descend off its left edge onto the lower ledge, and cross column four.；Align with the right door after a vertical wrap. Stopping at the far right misses the door because horizontal drift remains; a final left correction entered it.；A growing wave of bottom saws kills slow or paused traversals. The interrupted first full traversal died; the uninterrupted retry reached the exit support. | 旧稿连续地板和一柱，缺四按钮柱洞、交错横台和底锯。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-15-5 | Jump out of the starting notch onto the bottom corridor, run left and wrap to the right, then align over the hatch at642..750.；Jump onto that hatch's lower dashed line, release and jump again to its upper line.；Approach left to about402 before retreating right, wrap into the left side, and reach the next hatch at210..318; the direct left route meets a revealed saw.；Use two jumps through the third hatch, run right to the middle hatch at426..534, and use two jumps again.；On the next corridor, run left to about216. The front saw retreats to480 and waits while the rear saw enters from the left.；The successful sampled route starts right as the rear saw becomes visible near the left boundary, passes between the two saws and begins the final two jumps around730. Waiting until the rear saw reaches70 loses too much lead and dies before the hatch.；On the top corridor, approach left to about590, reverse right before the growing giant saw catches up, wrap into the left boundary and run right into the210 door.；The successful fifth-stage input trace returned to the map with the completed fifteenth door. A separate later capture confirmed that map and normal Space input subsequently entered the distinct sixteenth-stage layout. | 旧稿连续地板和一柱，缺五层两段单向跳口、前后锯夹行与诱巨锯绕屏。 | 原作/本地主要路线通过；精确参数与支路待验 |
| 1-16-1 | 走近200诱双锯，退到128外起跳并在左阶梯等回锯；再跳避回锯，向右跑过顶刺波进786传送门，回出生后再诱门左移；左返128起跳跨66..102新坑，进30左门。 | 旧稿只有平地、一个静态锯和移门，缺低顶四级阶梯、两锯、顶刺波、传送返程及新坑。 | 主路线通过，精确时序/碰撞仍有差异 |
| 1-16-2 | 早跳第一切口，被210柱回推后再跳；跨282切口，498柱回推时切口已填回；近627反向跳诱606落块和714柱，等填回后跳642..714；822附近再跳入894移后门。 | 旧稿两块碎地和短暂藏门，缺矩形台五次切口、三柱横推、填回、扩坑和右移出口。 | 主路线通过，精确时序/碰撞仍有差异 |
| 1-16-3 | 左地面三段跳，上246升台自动弹起到318长台；跳462缺口，分跳144/108/72隐形台进上门；追468移动底门，三次下落到435/543/651后右进858出口。 | 旧稿三浮台与直接右传送，缺地面标记区别、升台连续弹跳、隐形三阶和反复追移动下门。 | 主路线通过，精确时序/碰撞仍有差异 |
| 1-16-4 | 上下翻重力绕横梁，按下228、上336、下840、上228、下444、上606；回程绕开246顶刺，444两侧新刺通过原地绕屏直落按钮；绕过最后上下大锯，等间隙再绕屏下落到894门槽。 | 旧稿平地顶板及一次自动翻重力，缺绕屏横梁、六钮链、新刺和门槽追锯。 | 主路线通过，精确时序/碰撞仍有差异 |
| 1-16-5 | 右行逐个踩六凸钮，移动变慢、抖屏增强；出口移到30左边后立即左返，赶在右侧巨大锯齿压墙前进门；进入未编号景色门场景，拒绝传送后走左紫门回选关。 | 旧稿开场从右向左跨三刺，缺从左开始六钮减速抖屏、临末移门、巨型压墙和景色门后继。 | 主路线通过，精确时序/碰撞仍有差异 |

原作截图见 [现场记录目录](../research/poki-live/)，结构化记录见 [poki-live-observations.json](../research/poki-live-observations.json)。画面坐标按 `960×540` 归一化，实体尺寸为截图测量并取整。物理、触发范围和机关速度为复刻调校值，不能把机关方向与顺序一致写成完整 1:1 验收通过。

当前八十小关有原作成功和本地主要路线记录；16-1原作成功仍为三段连续录像。第四门第五关的[门内动画](../research/poki-live/1-4-5-native-door-entry.png)与[完成地图](../research/poki-live/1-4-5-completed-map.png)相互印证；[成功路线73帧](../research/poki-live/1-4-5-success-recording/frames.json)保存了原生输入中的实际画面。采样器曾把门内动画中角色不再呈黑色误报为异常退出，随后地图与第五门入口确认成功，没有仅凭“角色消失”作成功判断。此前失败的[连续记录](../research/poki-live/1-4-5-continuous-recording/frames.json)仍保留。

追击关重建后，移动实体增加可选`acceleration/maxSpeed`，致死圆点使用圆与矩形碰撞。第一轮全量路线发现触发区域过早，按原作第三组第二级静置安全的事实修正；最后下落也改为停在门底范围，避免仍在空中时跑过门。第二轮 [错误分支](../../only-one-door-replica/tests/poki-wave-fidelity-final.log)、[全量路线](../../only-one-door-replica/tests/poki-wave-routes-final.log)与[可见浏览器](../../only-one-door-replica/tests/poki-wave-browser.json)通过。复刻速度、连续加速度、触发中心576和碰撞边界仍是重建值；没有从墙钟采样反推为原引擎参数。下一步继续第八门及剩余主线，并持续参数标定。

第四门前四关新增`pickups`的隐藏、收集、陷阱和动作队列，参考分支绘制可收集圆点与承重圆点平台。原作第一关留下四颗圆点仍能过门，与S16攻略要求返回收集的表述不同，采用指定Poki实玩事实。画面对照又修正了末点回坑和第三关低点重复。当前四关浏览器结果见 [圆点输入记录](../../only-one-door-replica/tests/poki-dots-browser.json)，第一关另有 [原生键盘过门](../../only-one-door-replica/tests/poki-dots-native.json)。后者允许收集到坑上圆点并留下坑内三点；进门不依赖收集数量。

引擎新增 `pits`、`pitOpen` 和 `pitMorph`，同一组缺口同时用于渲染和碰撞裁切；缺口移动不承载玩家。前十五关使用单独的物理配置、落地进门和按键重开判定。第二道门末关新增 `when.afterEvent`，让后方刺波在完成凹槽避险后才可能触发。第三道门可站立柱均放在 `platforms`，使用现有平台位移、推挤及载人逻辑；没有用致死的 `blocks` 替代借柱路线。

当前版本的 `tests/fidelity.js` 检查前三道门的错误路线、正确路线、移动方向、低顶限制、等待死亡、凹槽避险、事件前置条件、扫柱出生点安全、载人、借柱及重开恢复。前十五关均在原作完成过门，并在复刻浏览器通过输入通路检查。当前版本20项浏览器回归通过，无脚本错误，结果见 [浏览器日志](../../only-one-door-replica/tests/poki-pillars-browser.json)。末个柱关另用原生方向键/W完成窄地等待、跨坑与过门，结果见 [独立输入和像素检查](../../only-one-door-replica/tests/poki-pillars-live-browser.json)。全体222条脚本路线通过只代表存在通关路径；旧工作索引的数量尚未在本Poki构建完整清点，剩余模板关仍需逐关重建。

第五关曾因只观察扩张后的地形而被误记为高台；本轮连续录像、独立 GIF 与 Poki 实跑共同纠正了初始地形及机关顺序。物理数值和触发窗口仍是复刻调校值。

第二道门通过连续实玩、47–94秒录像及独立文字攻略交叉核对。第一轮确认五关路线与死亡分支，第二轮检查出生点、柱底高度、凹槽避险与浏览器输入；第一刺关出生点按原始截图修正为582，第五刺关调整重建刺速后再次用原生键盘过门。未把这两轮检查当作原作物理参数标定。

第三道门以网页连续实玩、94–143秒辅助录像和S16文字/GIF对照。第五关网页可见的是整面墙推进，没有按攻略中的“钉子”称谓另加未观察到的刺波。第一轮确认原作五关解法，当前版本第二轮覆盖静置、错误方向、柱顶站立、移动柱载人和原生键盘过门；扫柱触发点曾误落在出生点内，已按原作静置安全的事实修正。两轮失败浏览器抽样及提前触发复现的旧结果保留在测试目录，不覆盖为成功。

参考绘制分支曾漏画地刺，碰撞仍生效。本轮补上12单位齿宽的纯色三角刺，并将原作Display P3截图用内嵌ICC转换到sRGB后取主要颜色。当前浏览器实际读到刺峰和地面`[204,132,5]`、刺旁背景`[247,198,79]`；这证明可见地刺已接通，不代表所有画面或物理已经1:1。

第五门通过指定Poki输入实玩核对了不同映射：第一关柱顶反向短路；第二关第一刺迎人挪动；第三关人物不跳而整组刺向上往返，门前新增第四刺；第四关正常方向、快速上冲与下降跨刺；第五关前三段改变方向、第四缝后保持右键。首次末关重建误加第四次反转，实际最终平台左键退向坑、右键到门，已据此删除。第五门[完成地图](../research/poki-live/1-5-5-completed-map.png)显示第六门可进入。

运行时新增`jumpControlsSpikes`共享往返位移及`fixedJump.fallSpeed`；前者关闭人物跳跃，后者上冲碰顶后按固定落速下降。参考绘制先画刺再画实体，使地刺穿入天花板时被遮住。两轮路线与错误分支修订后，[当前五关浏览器](../../only-one-door-replica/tests/poki-controls-browser.json)、[错误分支](../../only-one-door-replica/tests/poki-controls-fidelity-final.log)、[全量222路线](../../only-one-door-replica/tests/poki-controls-routes-final.log)通过。240单位往返距离、1200移动速度、2800上冲/1000下降速度及方向区域300/444/588仍是重建值，未冒称原引擎参数。

第六门本轮已重建五关并完成两轮核验。第一轮修正叠台起跳与空中越门路线；新增宽度动作命名为`platformResize`，避免覆盖既有角色`resize`。第二轮[五关可见浏览器](../../only-one-door-replica/tests/poki-platforms-browser.json)、[原生载人及过门](../../only-one-door-replica/tests/poki-platforms-native.json)、[失败分支](../../only-one-door-replica/tests/poki-platforms-fidelity-final.log)和[222条路线](../../only-one-door-replica/tests/poki-platforms-routes-final.log)通过。[20项浏览器回归](../../only-one-door-replica/tests/poki-platforms-e2e-regression.json)均`ok`且`errors=[]`；这是桌面浏览器与合成触屏通路，不是手机真机验证。循环载台速度120、折返距离468、缩窄延迟0.65、叠台速度300及地板升降仍是调校值。第一关前端失败原因和第四关完整重现时序尚待补查，不按旧攻略增加未看到的末台第二次消失。第六门末关控制器曾把门动画人物消失误报失败，保留原始日志；随后完成地图确认过门。

第七门本轮五关完成两轮核验。第一轮的通关检查未捕获弹簧腾空过慢和整组位移过慢，错误路线检查发现盲走也能躲过顶刺、踩到第一块错位弹簧；按[两段原作腾空轨迹](../research/poki-spring-flight-comparison.json)与[基座/横线像素分离](../research/poki-spring-separation-measurements.json)修正。最终[五关可见浏览器](../../only-one-door-replica/tests/poki-springs-browser.json)、[原生键盘过门](../../only-one-door-replica/tests/poki-springs-native.json)、[九条错误路线](../../only-one-door-replica/tests/poki-springs-fidelity-final.log)、[222条路线](../../only-one-door-replica/tests/poki-springs-routes-final.log)与[20项浏览器回归](../../only-one-door-replica/tests/poki-springs-e2e-regression.json)通过。原生检查记录浏览器失焦清键，并仅在观察到丢键后重新发原生键；运行时`step`未包装。第七门速度360、重力7000、起跳800、弹起1440、压缩0.04、基座脱离480和整组位移速度360仍是重建值，不能当作原引擎公式。当前是桌面浏览器实跑，手机真机、声音、秘密钥匙和精确死亡时序仍未完成。

第八门两轮核验：第一轮五条路线过门后，用错误选点实玩推翻第五关固定传送捷径；Pillow像素行扫描修正第四关缩地次数及下台移位。第二轮[五关可见浏览器](../../only-one-door-replica/tests/poki-portals-browser.json)、[第四关原生键盘](../../only-one-door-replica/tests/poki-portals-native.json)、[四条来源失败路线](../../only-one-door-replica/tests/poki-portals-fidelity-final.log)、[222条路线](../../only-one-door-replica/tests/poki-portals-routes-final.log)与[20项回归](../../only-one-door-replica/tests/poki-portals-e2e-regression.json)通过。[初始地形对照](../research/poki-portal-initial-comparison.json)是可见实体色遮罩比较，不是物理或1:1评分。原生左跳曾因松键跨进程延迟越过入口，保留失败记录；最终同时按下跳跃和左键的原生短按通过，运行时未包装。第八门仍缺首关完整成功时序、第四关持续右行完整死亡分支、末关最终落点及精确触发/动画/声音，继续保持未验收。

第九门两轮核验：首轮连续尺寸/来源失败检查与222条路线对照，拒绝第二关跳过右放大和回踩的通关。改为完整按钮顺序后，第二轮五关可见浏览器、第四关未包装运行时原生键盘、七条失败/输入检查通过。Pillow初始实体色遮罩发现并修正第二关左上缺墙；不是碰撞或1:1评分。第三关多一次校正跳及右脚收缩锚点、第四关1.8倍跑动支撑仍为未标定实现假设。该轮结束时原作位于第十门第一关，全主线、总数和手机真机尚未验收。

第十门第一关更新：两次逃门、旧门口出刺、消失后回左与回程追刺已重建。原作后继确认第二关，本地四事件可见浏览器、两条失败和222条路线通过。当时第二关只观察门顶逐个出现和右侧真门，存活解法随后已由完整返程与第三关后继补齐；死亡后假门消失不能当作机关独立消失。首帧跳键未生效与长采样残键等无效尝试保留，未用其否定玩法。该轮结束原作已通过第二关，位于第三关；全主线和精确1:1未完成。

第十门第二关更新：完整逐门去程、最左门触发右出口与整排门下沉、逐门返程及最后跃到安全地面均已实玩。原始返程日志在开门动画误标failed，独立第三关画面和三个黑进度格确认成功。本地七事件浏览器、三类失败/早折返检查及222条路线通过，已补灰色门顶及当前粉房间/棕墙配色。下沉速度8与触发/物理仍未精标，累计47关，全主线和手机未完成。

2026-11-24：第十门第三关原作蛇形通道、底层突现短刺与右长刺上进门，经独立第四关后继确认；本地重建并通过六分支和浏览器，累计48关来源/本地过门。恶魔脸过渡仅观察未复刻，参数/手机/精确1:1保持未验收。

2026-11-24：第十门第四关原作自动弹门顶、移动底座、末次右冲和独立第五关后继；本地无跳输入六次反弹过门，六分支/浏览器/静态地形对照通过，累计49关来源/本地过门。下坠灰左缘741纠正原750左缘推测；参数、过门脸、手机和精确1:1待验。

2026-11-24：第十门第五关控制对象转为门，左右移门/W跳刺后回到固定150角色；原作回地图并进下一锯门，本地七分支/浏览器通过。地刺阶梯轮廓优于三角；截图等重绘后重验，累计50关来源/本地过门。精确1:1、参数、恶魔脸/地图、全量计数与手机待验。

2026-11-24：第十一门五关按指定Poki正常实玩重建，累计55关来源/本地主要路线通过；修正越过停锯、变大后追、高速二次追击、近身缩锯再暴长、蛇廊爬梯伏击和上下轮换乘。y(x)对照选择离散补偿跳弧，落速用可见位移比重建。第三关右下弹板支路与轮侧接触等仍待实测，完整1:1未完成。

2026-11-24：第十二门五关主要机关与路线按指定Poki实玩重建，累计60关来源/本地主要路线通过。新增自动飞鸟、无限松按拍翅、按钮折返、抬高出口、渐慢内收刺、七管去返、交替升块及末按钮迎面移动；精确1:1和全主线仍未完成。

2026-11-24：第十三门五关原作/当前本地主要路线通过，累计65关；重建落地翻重力、沉台/缩顶、横向发射升门、左墙新顶台/下降齿块和六轮双廊追锯。精确1:1与全部主线未完成。

2026-11-24：第十四门五关原作/当前本地主要路线通过，累计70关；重建三刺弹起、升台三锯/缩台、按钮变速追锯、慢落四按钮及五台换乘。精确1:1与全部主线未完成。

2026-11-24：第十五门五关原作/当前本地主要路线通过，累计75关；重建双轴绕屏换门、升起横移五锯、回安全台开笼、四按钮柱洞及五层两段跳口/前后追锯/诱巨锯。精确1:1与全部主线未完成。

2026-11-25：终门五关按指定Poki重建并通过当前浏览器主线、错路和重开，累计80条来源/本地主线记录；未编号结尾返回本地选关。精确1:1、16-1整段来源复验、PartII等剩余主线和手机仍未完成。

主机关与本地主要路线已通过，精确1:1仍未完成。16-1原作成功仍是三段连续记录，整段重录待补；16-2本地采用明确等待及填回时序，原作横推的两种时机、额外落块和门速度需标定；16-3升台一侧碰撞、隐形台边界和下门轨迹未精确量取；16-4锯端点/周期、末门柱缩去方式与源画面108高可见头部尚有差异，本地最后等0.3秒，原作等24采样帧，二者不得写成相同参数；16-5当前只降低跑速，原作是否整体时间缩放、巨型轮廓、抖屏和门动画未标定；未编号结尾返回的是本地选关，原作地图/恶魔眼动画尚未完整复刻。剩余PartII及后续主线、全量清点、前门支路和手机未验收。

### 2026-11-25 · Balls 本地重建与核验

Balls五个本地草稿已替换并在当前浏览器通关；第2至5关原作/本地主机关、错路和重开通过，累计84条主路线记录。首关慢追随只是可玩草稿，完整来源输入和近身追随机制尚缺，不计入核验。222是工作槽数，85个实现带reference，精确1:1全false、真实总数仍null。

[Balls完整来源](../research/poki-size-live-observations.json)

| 小关 | 核心机关 | 当前状态 |
| --- | --- | --- |
| 2-1-1 | 踏钮、变薄横梁、随角色横移的圆物与末段显露移门 | 可玩草稿，未核验 |
| 2-1-2 | 固定半径顶部巨圆上下弹跳，提前出发穿过抬升窗口 | 主机关/本地浏览器/错路重开通过，非精确1:1 |
| 2-1-3 | 七圆交错弹跳，分段等圆后跨末段新坑 | 主机关/本地浏览器/错路重开通过，非精确1:1 |
| 2-1-4 | 三圆横移弹跳、三处小刺与需接住的弹跳移门 | 主机关/本地浏览器/错路重开通过，非精确1:1 |
| 2-1-5 | 五个可承载弹跳圆，逐圆上升起跳到右门台 | 主机关/本地浏览器/错路重开通过，非精确1:1 |

精确1:1未完成。第二关巨圆入口、周期、碰撞和早出发窗口仍为重建；第三关新出生/重试相位与首段等待有差异；第四关圆球相位分离、门运动和小刺碰撞未精确标定；第五关支撑曲面、下降时接触及跳输入时机仍待来源对照。HUD、人物动画、底刺轮廓、地图/脸和手机未验收。

### 2026-11-25 · Platforms归位与Part II入口恢复

Platforms复玩已正确归1-6-1至5，旧2-2重复计数撤回。当前84条来源/本地主路线、85个带reference实现；原作总数仍未核实，精确1:1全部false。真正Part II第二门已进入并采到绿色方柱/刺坑初态，尚未通关。

[编号与来源复核](../research/poki-second-door-live-observations.json)

旧2-2-1至5是误返第一组地图后重玩的Platforms，已归1-6-1至5，不增加来源通关计数。原始文件名保留作追溯。真正Part II第二门已经通过紫箭头进入：绿色房间、两个方柱和两段刺坑，首关出生78/222、门858/216；与Platforms布局不同。Balls位于已留证的紫色Part II地图，2-1映射保留。

### 2026-11-25 · 真正Part II第二门首关

真正Part II第二门首关已重建推箱填坑并通过当前浏览器主线、两错路、停推和R。来源/本地主路线85条、带reference实现86；本地现有218条运行路线通过，旧222仅历史工作槽数。来源首关分段留证，精确1:1及真实原作总数仍未核实。

[指定来源实玩](../research/poki-part-two-shapes-live-observations.json)

精确1:1未完成：推箱摩擦5000、重力1800、速度200、跳速420为可见轨迹调校值；反向推动、碰撞窗口、完整连续首关录像、人物/HUD和手机仍待核验。

### 2026-11-25 · 真正Part II第二门第二关

真正Part II第二门前两关已重建并通过当前浏览器主路、错路和R。当前86条来源/本地主路线、87个reference实现、219条本地运行路线；第2关连续来源录像确认三格后继。精确1:1、真实总数和手机仍未核验。

精确1:1未完成：回挤速度180、方块摩擦900、跳速420/重力1800与挡柱时间为重建值；梁端等待分支、完整形状边界、HUD/人物和手机仍待核验。

[原作实玩](../research/poki-part-two-shapes-live-observations.json)

### 2026-11-25 · 真正Part II第二门第三、四关

真正Part II第二门前四关已重建并通过当前浏览器主路、错路和R。当前88条来源/本地主路线、89个reference实现、221条本地运行路线；第3/4关有连续原作与独立后继。第5关门前机关、精确1:1、真实总数和手机仍未核验。

两条浏览器主路、一条被挡错路、三条死亡错路、两次R与221条本地路线通过。第3关cap缩小/消失、第4关变宽和逃门的精确条件仍待核实；初态地形IoU1.0只限排除HUD与门的纯色掩码。

[原作与本地证据](../research/poki-part-two-source-third-fourth-checkpoint.json)

### 2026-11-25 · 第五关填坑传送与抢跑返程已核实

真正Part II第二门五关已重建并通过当前浏览器主路、错路和R。当前89条来源/本地主路线、90个reference实现、222条本地运行路线；第5关连续原作确认填坑后传回顶层再抢跑回图。继续第三门及后续主线；精确1:1、真实总数和手机仍未核验。

[第5关证据](../research/poki-part-two-fifth-checkpoint.json)

### 2026-11-25 · 第三门升块通道前两关已实玩

真正Part II第三门前两关已重建并通过当前浏览器主路、错路和R。累计91条来源/本地主路、92个reference实现、222条本地运行路线；第三关已进入，盲走错路已留证，继续全部后续主线。精确1:1、真实总数和手机仍未核验。

[前两关证据](../research/poki-part-two-tunnels-checkpoint.json)

### 2026-11-25 · 第三门升柱背推与扩坑已实玩

Part II第三门前三关已原作通过并重建，当前浏览器主路、错路与R核验；累计92条来源/本地主路、93个reference、222条本地路线。第三关新增背推和末坑加宽，第四关已进入。动态精确1:1、真实总数和手机未核验。

[前三关证据](../research/poki-part-two-tunnels-checkpoint.json)

### 2026-11-25 · 第三门五井与窄刺门槽已实玩

Part II第三门前四关已原作通过并重建，累计93条来源/本地主路、94个reference、222条本地路线。第四关五井与窄刺门槽主路、错路和R已跑；第五关实玩中。动态精确1:1、真实总数和手机未核验。

[前四关证据](../research/poki-part-two-tunnels-checkpoint.json)

### 2026-11-25 · 第三门五关实玩与凹室升球已重建

Part II第三门五关已原作通过并重建，累计94条来源/本地主路、95个reference、222条本地路线。第五关中洞、侧刺、凹室升球主路/错路/R已跑；继续第四门。动态精确1:1、真实总数和手机未核验。

[五关证据](../research/poki-part-two-tunnels-checkpoint.json)

### 2026-11-25 · 第四门旋转墙与三块反转板

Part II第四门前两关原作通过并重建，累计96条来源/本地主路、97个reference、222条本地路线。旋转墙与三板主路、四反例、六次R通过；继续第三关大方块。动态精确1:1、真实总数、HUD和手机未核验。

[旋转机关证据](../research/poki-part-two-fourth-door-checkpoint.json)

### 2026-11-25 · 旋转方块与延迟伸桥

Part II第四门第三关原作完整通路与本地实玩通过；累计97条来源/本地主路、98个reference、222条本地路线。抬升桥撤回、旋转方块与延迟伸桥已重建，一主路、两失败路线、三次R通过；继续第四关。动态精确1:1、真实总数、HUD和手机未核验。

[方块关证据](../research/poki-part-two-rotation-3-source.json)

### 2026-11-25 · 竖柱下移与翻板折返

Part II第四门第四关原作与本地实玩通过；累计98条来源/本地主路、99个reference、222条本地路线。竖柱退开下移与三板翻转已重建，一主路、两失败路线、三次R通过；继续第五关。动态精确1:1、真实总数、HUD和手机未核验。

[竖柱翻板关证据](../research/poki-part-two-rotation-4-source.json)

### 2026-11-25 · 移动长板与齿轮反追

Part II第四门五关原作与本地实玩通过；累计99条来源/本地主路、100个reference、222条本地路线。第五关已重建长板绕行与齿轮移位反追，一主路、三失败路线、四次R通过。继续原作后续主线；动态精确1:1、真实总数、HUD和手机未核验。

[第五关证据](../research/poki-part-two-rotation-5-source.json)

### 2026-11-25 · 格子门前四关重建与连续实玩

Part II第五门前四关原作与本地连续实玩通过；累计103条已核来源/本地主路、104个reference、222条本地路线。四条主路、七个反例/替代路线、十一回R和36px松键整格完成已核验。初态静态墙体在列明排除区外像素一致；第五关、动态精确1:1、真实总数、HUD和手机仍待核验。

[来源、运行与剩余差距](../research/poki-part-two-grid-checkpoint.json)

### 2026-11-25 · 第五格子门五关实玩

Part II第五门五关原作与本地连续实玩通过；累计104条已核来源、105个reference、222条本地路线。五条主路、十一项反例/替代路线、十六次R已核验；初态墙体与上排两处移动块掩码在列明排除区外一致。机关精确动态、角色剪影、HUD、真实总数与手机仍待核验，继续第六门。

[实玩与差距](../research/poki-part-two-grid-checkpoint.json)

### 2026-11-25 · 第六落物门前两关重建

第六落物门前两关原作与本地连续实玩通过；累计106条已核来源、107个reference、222条本地路线。两条主路、五项反例、R重开与自动进入第三关已核验；指定地形、刺与支点像素区域一致。时速、碎片、精确碰撞、角色、HUD、真实总数和手机仍待核验，精确1:1保持未通过。

[来源与本地核验](../research/poki-part-two-sixth-checkpoint.json)

### 2026-11-25 · 第六落物门第三关重建

第六落物门前三关原作与本地实玩通过，连续进入第四关；累计107条已核来源、108个reference、222条本地路线。第三关四轮空缺、横移诱骗、滚罐、五项反例和R重试已核验；指定地形与两种罐子轮廓一致。原生动态、精确碰撞、HUD、真实总数和手机仍待核，精确1:1未通过。

[来源与当前本地核验](../research/poki-part-two-sixth-checkpoint.json)

### 2026-11-25 · 第六落物门第四关重建

第六落物门前四关原作与本地实玩通过，连续进入第五关；累计108条已核来源、109个reference、222条本地路线。第四关双按钮改向加速、五排落罐和出口升块已重建；六项反例、R重试、所选地形按钮罐子轮廓及排布已核验。原生动态、精确碰撞、HUD、真实总数和手机仍待核，精确1:1未通过。

[来源与当前本地核验](../research/poki-part-two-sixth-checkpoint.json)

### 2026-11-25 · 第六落物门第五关重建

第六落物门五关原作通关与本地实玩通过，本地整门连续进入第七门；累计109条已核来源、110个reference、222条本地路线。第五关交替缺口、移位与再生掩护、自动退门已重建；七项反例、八次R重试、十项PNG地形对照和一项逐帧像素行对照已核验。第五关原作单段记录、原生动态、HUD、真实总数和手机仍待核；精确1:1未通过。

[来源与当前本地核验](../research/poki-part-two-sixth-checkpoint.json)

### 2026-11-25 · 第七弹体组重建与实玩

第七弹体组五关原作通过且本地浏览器重建通过；五关连续进入第八组。累计114条已核来源、115个reference、222条本地路线；11条对照路线、R复位与五张初始蓝色地形像素核对已通过。第一关以独立后继确认、第五关为两段续接；射击/追踪参数、精确碰撞、动态像素、HUD、真实总数和手机待核，精确1:1未通过。

[第七组证据](../research/poki-part-two-seventh-checkpoint.json)

### 2026-11-25 · 第八自动弹跳组前三关重建

第八自动弹跳组前三关原作过门并在本地浏览器走通，连续进入第四关；117条已核来源、118个reference、222条本地路线。10条对照、R、初始蓝色像素通过；第一关失败碰撞/时序仍有差距，第四原作未过门，精确1:1与手机待核。

[第八组证据](../research/poki-part-two-eighth-checkpoint.json)

### 2026-11-25 · 第八组后两关重建与五关连续实玩

第八组五关原作和本地浏览器均过门，五关连续进入第九组；119条已核来源、120个reference、222条本地路线。后两关初始/机关蓝色地形掩码0差异；精确时序、碰撞、完整画面与手机仍未通过。

[第八组证据](../research/poki-part-two-eighth-checkpoint.json)

### 2026-11-26 · 第九组重建与五关连续实玩

第九组五关原作和本地浏览器均过门，本地五关连续进入2-10-1；124条已核来源、125个reference、222条本地路线。十三项蓝色地形掩码0差异；精确1:1与手机仍未通过。

[第九组证据](../research/poki-part-two-ninth-checkpoint.json)

### 2026-11-26 · 第十倒置重力组重建与五关连续实玩

第十组五关原作过门已有冻结记录，本地重建五关并以浏览器当前动画循环的正常键盘事件连续进入 `2-11-1`。恢复倒挂跨缝、三层顶刺折返、逐阶出锯、慢走退门和移动顶梁传送。首轮末锯失败，经源画面确认采样行264不等于圆心252；第二轮地形对照又修正两侧挡块仅36高。当前版本五关连续过门、222条路线及漏跳/直接追门/错误左传送/静止分支检查通过。初始地形遮罩剩余差异集中于门描边和第三关动态锯位置，不是精确1:1验收。原作第四、五关单段录像、末次短跳成因、精确时序与碰撞、完整像素/HUD/地图和手机仍待核。

[第十组当前版本证据](../research/poki-part-two-tenth-reconstruction.json)

### 2026-11-26 · 第十一组第一关实玩与重建

第一关已从原作出生点连续走到门内，并在重开后确认第二关的四层平台布局和两枚实心进度格。固定落点逐跳路线避开全部上下两组交替刺；四秒无输入原作记录否定了“按键切换地刺”的假设，切换发生在人物静止时。本地当前版本正常键盘事件过门、无跳跃撞刺、静止交替、原生方向键/跳跃/R复位及222/222全量路线回归通过。初始原生调色与地形对照已核；门描边、完整HUD、精确相位/物理及手机仍未验收。

第二关已经实测到快慢交替、右/左/右三处下降口和下降后出现的中层往返锯；尚无第二关过门，不把跨越首刺与第一个下降口的分段成功记为整关完成。

[第十一组第一关当前证据](../research/poki-part-two-eleventh-first-reconstruction.json)

### 2026-11-26 · 第十一组第二关过门与重建

原作用正常键盘路线跨上刺、跳过往返锯、经过第三层张开的534–606缺口、跨底层462–606长坑，正常过门后自然结束广告并进入第三关，HUD三格填充。可见记录测得约75/450变速，约1.2秒交替；精确重开相位未证实。本地第二关已重建，420跳速在底坑碰到上层侧壁的候选失败，390跳速候选按原作浅跳通过。当前浏览器连续过第一、二关到`2-11-3`，原生方向键/跳跃/R、静止变速、直跑撞刺与222条路线回归通过。完整冻结177份文件，精确物理/时序/碰撞、演员/门/HUD及手机仍未验收。

[第十一组第二关当前证据](../research/poki-part-two-eleventh-second-reconstruction.json)

### 2026-11-26 · 第十一组第三关过门与重建

原作第三关已正常过门到第四关，HUD四格填充。记录分为R5从出生登到714/222和R6继续跳穿顶台、踩升起的块、登屋顶并进门，单段完整录像仍待补。三段桥面会伸缩，中段台阶570→606后约1.2秒返回；上层750块升起到216。实际跳跃否定“顶台完全阻挡上跳”的假设，可从下方穿过。当前本地浏览器连续过前三关到`2-11-4`、222条路线、原生方向键/跳跃/R、静止桥面伸缩及直跑被首级挡住的检查通过。继续第四、五关；精确时序、碰撞、动态像素/HUD及手机仍待验收。

[第十一组第三关当前证据](../research/poki-part-two-eleventh-third-reconstruction.json)

### 2026-11-26 · 第十一组第四关过门与重建

原作第四关已正常过门到第五关，最新原生画面显示五格填充HUD和一排分离平台。上层390–426落脚台靠近后左移至354–390；下层靠近480后，354–498地刺区清空、498台冒刺，588附近升起新台阶。站在原落脚台等待的路线失败；在清空区等右侧完整收刺，再越过陷阱台、登新台阶的路线通过。成功路线仍为分段记录。当前本地浏览器连续过前四关到`2-11-5`，原生方向键/跳跃/R、未触发陷阱关闭、静止刺周期、直跑撞刺及222条路线回归通过。冻结553份证据和版本文件；第五关与后续主线继续实玩，精确几何/触发/相位/碰撞、动态像素/HUD和手机仍待验收。

[第十一组第四关当前证据](../research/poki-part-two-eleventh-fourth-reconstruction.json)

### 2026-11-26 · 第十一组第五关过门与重建

原作第五关以一次原生按键记录连续跳过七个36宽缺口，门旁849/258后人物消失；后续原生截图确认完成地图，再正常进入第十二组第一关。相同右键会周期性反向，切换也发生于空中；根据可见位移换键的路线通过，固定右键路线先前进后退回左边界。未观察到旧近似中的锯或弹体。本地已恢复288–360平台行、出生42/258、门858/252和周期反转，浏览器连续过五关到`2-12-1`，原生右键/跳跃/R、同键反向、静止周期、漏跳坠落及222条路线检查通过。1.2秒正常加1.2秒反向仍为重建参数，准确周期/重开相位、物理与碰撞、动态像素/HUD和手机未验收；继续第十二组及所有剩余主线。

[第十一组第五关当前证据](../research/poki-part-two-eleventh-fifth-reconstruction.json)

### 2026-11-26 · 第十二组第一关持续飞行与五按钮过门

原作以原生方向键与持续上键完整完成五按钮路线并进入第二关。第四顶按钮在靠近后缩回并冒刺，持续顶住的R8失败；R9立即松上并左移，再按第五按钮、等门从右侧滑入后正常过门。本地已替换旧大空隙近似，恢复持续推力、两侧平台、顺序按钮、第四顶刺和移动隐藏门。当前浏览器正常路线过门，直跑坠落、静止稳定、顶刺停留失败；第二轮连续进入`2-12-2`，原生按住上键/松开/R通过，初始同色地形掩码0像素差异及222条路线回归通过。精确推力/制动/触发范围和时序、碰撞、烟粒/人物、完整HUD/地图及手机仍未验收，继续剩余主线。

[第十二组第一关当前证据](../research/poki-part-two-twelfth-first-reconstruction.json)

### 2026-11-26 · 第十二组第二关伸长柱与换边按钮

原作用原生按键单段走完五按钮、打开右侧门笼并正常进入第三关。第一输入消去出生台并使中央柱子伸长，按钮与按下后的凸点随柱底下移；前四个左右交替，最后一个靠近柱底时由左换右，需要立即折返。本地已替换旧近似，恢复出生台、柱子、底刺、门笼与五个栏杆。第一轮正常路线过门、直跑撞刺、静止保持出生台；像素对照发现第三栏杆多画108像素，修正到855–861后同色地形掩码0差异。当前第二轮正常路线过门、错误追原左按钮未开末栏、前两关连续进入`2-12-3`，原生方向键/持续上键/松键/R及222条路线回归通过。冻结103份当前版本与本地证据，精确柱速、按钮和换边触发、门笼碰撞、烟粒/人物/HUD/地图与手机仍未验收，继续剩余主线。

[第十二组第二关当前证据](../research/poki-part-two-twelfth-second-reconstruction.json)

### 2026-11-26 · 第十二组第三关移门与大锯折返

原作第三关以R3原生按键单段从出生点绕过大T顶刺、到右侧触发移门、立即从上方返回左侧，进入移回390/360的门。后续原生截图确认第四关四格HUD和新平台布局；原始控制器在转场1.2秒时误标actor-lost，保留原始记录并以真实后继画面校正结论。R1继续追旧右门被延迟出现的大锯击中；R3记录到锯从右侧长大、向右/上/左/下巡行。本地恢复T、移门与巡锯，普通浏览器键盘路线过门，错误追右门撞锯，静止稳定。当前初始同色地形掩码0差异、原生方向键/顶板与中柱实体阻挡/持续飞行/松键/R、前三关连续进入`2-12-4`和222条路线回归通过；冻结177份来源、本地证据与版本文件。精确推力、门触发/过柱遮挡、锯长大及巡行时序、碰撞、像素顶刺/锯/人物/HUD/地图和手机仍未验收，继续第四关及剩余主线。

[第十二组第三关当前证据](../research/poki-part-two-twelfth-third-reconstruction.json)

### 2026-11-26 · 第十二组第四关假按钮与追踪弹

原作以R13原生按键单段完成首个顶按钮、第二右侧按钮，绕过第三个假按钮，按第四底部与第五右侧按钮；门从左边滑出后，先高飞右侧、向左返回，追踪弹靠近时俯冲，最后从左边爬升过门。独立后继截图确认第五小关五格HUD。按假按钮会减慢横向与推力，固定高处回程失败。本地恢复分离平台、必要按钮序列、假按钮减速、追踪弹和滑动左门；首轮正常路线过门、高处返回被弹击中、假按钮减速，当前第二轮重验及前四关连续进入`2-12-5`。原生方向键/持续上键/松键/R、455850个初始地形与按钮掩码像素零差异、222条路线与已有弹体反例回归通过；冻结110份当前本地证据与版本文件。精确减速比例、弹体转向/速度/碰撞、按钮和滑门时序、完整演员/HUD/地图与手机仍未验收，继续第五关及所有剩余主线。

[第十二组第四关当前证据](../research/poki-part-two-twelfth-fourth-reconstruction.json)


第十二组第五关：竖向喷气背包

原作R26以一次原生按键记录越过两排锯、按两块浮动按钮，诱发上层炮台后退回右侧开口等弹通过，再诱发迷宫第二挡板向右换边，从左侧飞到390/-1440出口；独立原生截图确认返回大地图。本地恢复竖向滚动、延迟尖刺、按钮开口、两层炮弹、追赶大锯和换边挡板。首轮浏览器正常路线通过，直冲炮弹失败，走原右侧迷宫通道被锯追上；修正起始尖刺显露条件后，当前版本连续过五关至2-13-1，原生方向键/持续上键/松键/R、初始地形掩码零差异、222条路线及弹体回归通过。相机、触发/速度/时序、碰撞、动态全像素、人物/烟/HUD/地图和手机仍未验收，继续所有剩余主线。
