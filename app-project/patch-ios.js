// Run after "npx cap add ios" (on a Mac). Makes the iPhone/iPad project ready for AdMob + landscape only.
// The game is for children: it never asks for tracking permission (no App Tracking Transparency popup),
// so do NOT add NSUserTrackingUsageDescription.
const fs=require('fs'),path='ios/App/App/Info.plist';
// >>> PUT YOUR iOS AdMob APP ID HERE (admob.google.com > Apps > your iOS app > App settings). This one is Google's TEST id. <<<
const ADMOB_IOS_APP_ID='ca-app-pub-1207843103281016~7681038609'; // QSMaster Shake iOS (real)
let p=fs.readFileSync(path,'utf8');
const put=(key,xml)=>{const re=new RegExp('\\s*<key>'+key+'</key>\\s*(<string>[^<]*</string>|<true/>|<false/>|<array>[\\s\\S]*?</array>)');p=p.replace(re,'');p=p.replace(/<\/dict>\s*<\/plist>\s*$/,`\t<key>${key}</key>\n\t${xml}\n</dict>\n</plist>\n`)};
put('GADApplicationIdentifier',`<string>${ADMOB_IOS_APP_ID}</string>`);
// Google and its ad buyers (list from developers.google.com/admob/ios/3p-skadnetworks, Dec 2026)
const SKAN='cstr6suwn9 4fzdc2evr5 2fnua5tdw4 ydx93a7ass p78axxw29g v72qych5uu ludvb6z3bs cp8zw746q7 3sh42y64q3 c6k4g5qg8m s39g8k73mm wg4vff78zm 3qy4746246 f38h382jlk hs6bdukanm mlmmfzh3r3 v4nxqhlyqp wzmmz9fp6w su67r6k2v3 yclnxrl5pm t38b2kh725 7ug5zh24hu gta9lk7p23 vutu7akeur y5ghdn5j9k v9wttpbfk9 n38lu8286q 47vhws6wlr kbd757ywx3 9t245vhmpl a2p9lx4jpn 22mmun2rn5 44jx6755aq k674qkevps 4468km3ulz 2u9pt9hc89 8s468mfl3y klf5c3l5u5 ppxm28t8ap kbmxgpxpgc uw77j35x4d 578prtvx9j 4dzt52r2t5 tl55sbb4fm c3frkrj4fj e5fvkxwrpn 8c4e2ghe7u 3rd42ekr43 97r2b46745 3qcr597p9d'.split(' ');
put('SKAdNetworkItems','<array>\n'+SKAN.map(i=>`\t\t<dict><key>SKAdNetworkIdentifier</key><string>${i}.skadnetwork</string></dict>\n`).join('')+'\t</array>');
put('UIRequiresFullScreen','<true/>');
put('UIStatusBarHidden','<true/>');
put('UIViewControllerBasedStatusBarAppearance','<false/>'); // never show the clock / Wi-Fi / battery over the game
// iPhone: landscape AND upright. When the phone is upright the game turns itself sideways (fit() in index.html), and the
// iOS home bar follows the phone, so you can leave the game from the bottom or from the side.
put('UISupportedInterfaceOrientations','<array>\n\t\t<string>UIInterfaceOrientationLandscapeLeft</string>\n\t\t<string>UIInterfaceOrientationLandscapeRight</string>\n\t\t<string>UIInterfaceOrientationPortrait</string>\n\t</array>');
put('UISupportedInterfaceOrientations~ipad','<array>\n\t\t<string>UIInterfaceOrientationLandscapeLeft</string>\n\t\t<string>UIInterfaceOrientationLandscapeRight</string>\n\t</array>');
put('ITSAppUsesNonExemptEncryption','<false/>');
fs.writeFileSync(path,p);console.log('Info.plist patched for Master Shake');

// Game-style home bar: the first swipe only shows the bar, a second (strong) swipe leaves the game, so children don't exit by accident.
// Capacitor's view controller can't be subclassed for these properties, so we swap in the two answers at launch (ObjC runtime).
{const ad='ios/App/App/AppDelegate.swift';let a=fs.readFileSync(ad,'utf8');
 if(!a.includes('enum GameChrome')){
  a+=`

// QSMaster Shake: double swipe to leave the game, and the home bar fades out while playing
import ObjectiveC
enum GameChrome {
    static func install() {
        let cls: AnyClass = CAPBridgeViewController.self
        let edges: @convention(block) (AnyObject) -> UInt = { _ in UIRectEdge.all.rawValue }
        class_replaceMethod(cls, #selector(getter: UIViewController.preferredScreenEdgesDeferringSystemGestures), imp_implementationWithBlock(edges), "Q@:")
        let hide: @convention(block) (AnyObject) -> Bool = { _ in true }
        class_replaceMethod(cls, #selector(getter: UIViewController.prefersHomeIndicatorAutoHidden), imp_implementationWithBlock(hide), "B@:")
        class_replaceMethod(cls, #selector(getter: UIViewController.prefersStatusBarHidden), imp_implementationWithBlock(hide), "B@:")
    }
}
`;
  if(!/import Capacitor/.test(a))a='import Capacitor\n'+a;
  a=a.replace(/(didFinishLaunchingWithOptions[^{]*\{)/,'$1\n        GameChrome.install()');
  fs.writeFileSync(ad,a)}
 console.log('GameChrome installed:',a.includes('GameChrome.install()'))}
