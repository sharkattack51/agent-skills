# 特殊表記・エイリアス対応表

- `github/gitignore` リポジトリのファイル名は単純なキャメルケースでは表現できないものが多い（複合語の途中に大文字が入る、略語がそのまま大文字になる、など）。
- 入力された環境名／言語名を小文字化した上で、まずこの表に一致するキーがないか探すこと。
- 一致すれば右側の表記をそのまま使う。一致しなければ、本体の SKILL.md に書いてあるキャメルケース変換ルールに従う。

## 区切りなし複合語

| 入力(小文字) | 変換後 |
|---|---|
| appengine | AppEngine |
| adventuregamestudio | AdventureGameStudio |
| appceleratortitanium | AppceleratorTitanium |
| archlinuxpackages | ArchLinuxPackages |
| cfwheels | CFWheels |
| cmake | CMake |
| cakephp | CakePHP |
| chefcookbook | ChefCookbook |
| codeigniter | CodeIgniter |
| commonlisp | CommonLisp |
| craftcms | CraftCMS |
| episerver | EPiServer |
| expressionengine | ExpressionEngine |
| extjs | ExtJs |
| flaxengine | FlaxEngine |
| forcedotcom | ForceDotCom |
| fuelphp | FuelPHP |
| gitbook | GitBook |
| githubpages | GitHubPages |
| igorpro | IGORPro |
| jboss | JBoss |
| kicad | KiCad |
| labview | LabVIEW |
| langchain | LangChain |
| lemonstand | LemonStand |
| metaprogrammingsystem | MetaProgrammingSystem |
| modelsim | ModelSim |
| moonbit | MoonBit |
| ocaml | OCaml |
| opencart | OpenCart |
| oracleforms | OracleForms |
| playframework | PlayFramework |
| purescript | PureScript |
| rescript | ReScript |
| rhodesrhomobile | RhodesRhomobile |
| scons | SCons |
| seamgen | SeamGen |
| sketchup | SketchUp |
| solidworks | SolidWorks |
| sugarcrm | SugarCRM |
| symphonycms | SymphonyCMS |
| testcomplete | TestComplete |
| turbogears2 | TurboGears2 |
| twincat3 | TwinCAT3 |
| unrealengine | UnrealEngine |
| visualstudio | VisualStudio |
| wordpress | WordPress |
| zendframework | ZendFramework |

## 略語・特殊表記（そのまま大文字など）

| 入力(小文字) | 変換後 |
|---|---|
| al | AL |
| cuda | CUDA |
| dm | DM |
| gwt | GWT |
| hip | HIP |
| iar | IAR |
| ros | ROS |
| vba | VBA |
| tex | TeX |
| ue | UnrealEngine |
| vs | VisualStudio |

## 区切り文字を保持すべき名前

| 入力(小文字) | 変換後 |
|---|---|
| c++ | C++ |
| objective-c | Objective-C |
| solidity-remix | Solidity-Remix |
| ssdt-sqlproj | SSDT-sqlproj |
| jenkins_home | JENKINS_HOME |
| ecu.test | ecu.test |

## キャメルケース変換すると誤った大文字化になる例外

| 入力(小文字) | 変換後 |
|---|---|
| bun | bun |

## サブディレクトリにあるテンプレート

| 入力(小文字) | 変換後 |
|---|---|
| vue | community/JavaScript/Vue |

## 表にない代表例（参考・キャメルケース変換で十分なもの）

これらは表に載っていないが、そのままキャメルケース変換すれば正しいファイル名になる。
| 入力 | 変換後 |
|---|---|
| unity | Unity |
| node | Node |
| python | Python |
| go | Go |
| rust | Rust |
| java | Java |
| swift | Swift |
| composer | Composer |
| terraform | Terraform |
