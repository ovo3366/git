<template>
  <view id="page_user" class="page_user" :style="{ paddingTop: vuex_custom_bar_height + 'px' }">
    <tn-nav-bar :isBack="false" :bottomShadow="false" :isScan="true">个人中心</tn-nav-bar>
    <!-- 用户栏模块(开始) -->
    <view class="user">
      <!-- 头像 -->
      <view class="left">
        <view class="avatar">
          <image :src="$fullImgUrl(userInfo.avatar) || '/static/img/default.png'"></image>
        </view>
        <view class="base-info" v-if="token">
          <view class="username">{{ userInfo.nickname }}</view>
          <view class="signature">{{ userInfo.user_group }}</view>
                </view>
        <view class="base-info" v-else @click="toLogin">
          <view class="username">游客</view>
        </view>
              <uni-badge size="small" :text="msgSum" absolute="rightTop" type="error" :offset="[4,4]" v-if="messageInformListAll.length > 0">
          <uni-icons @click="$navTo('/pagesA/user/releasing_notices?follower_id=' + userInfo.user_id)" type="notification" size="28" style="color: #333"></uni-icons>
        </uni-badge>
            </view>
      <!-- 右侧其它 -->
      <view class="other">
        <view class="user-info-btn" @click="$navTo('/pagesA/user/info')">
          <text class="iconfont icon-jinggao"></text>
          基本信息
        </view>
            </view>
    </view>
    <!-- 用户栏模块(结束) -->
    <view class="split"></view>
    <view class="menu-group my-data">
      <view class="menu-row-sm">
        <view v-if="$check_action('/collect/list', 'get')" class="menu-item collect" @click="$navTo('/pagesA/user/collect?title=' + $page_title('/collect/list'))">
          <image class="menu-img" :src="'/static/img/default.png'"></image>
          <view class="name">{{ $page_title("/collect/list") || '收藏记录' }}</view>
        </view>
        <view v-if="$check_action('/praise/list', 'get')" class="menu-item data" @click="$navTo('/pagesA/user/praise?title=' + $page_title('/praise/list'))">
          <image class="menu-img" :src="'/static/img/default.png'"></image>
          <view class="name">{{ $page_title("/praise/list") || '点赞记录' }}</view>
        </view>
        <view v-if="$check_action('/comment/table', 'get')" class="menu-item comment" @click="$navTo('/pagesA/user/comment?title=' + $page_title('/comment/table'))">
          <image class="menu-img" :src="'/static/img/default.png'"></image>
          <view class="name">{{ $page_title("/comment/table") || '评论管理' }}</view>
        </view>
        <view class="menu-item data" v-if="chartAble" @click="$navTo('/pagesA/user_center/index')">
          <image class="menu-img" :src="'/static/img/default.png'"></image>
          <view class="name">统计</view>
        </view>
      </view>
    </view>

    <view class="split"></view>
    <!-- 自定义栏模块(开始) -->
    <view class="nav-list">
      <view v-for="(item, index) in cellList" :key="index" v-if="$check_action(item.auth, 'get')">
        <tn-list-cell
            @click="$navTo(item.url)"
            :arrow="true"
        >
          <view class="nav-list-row">
            <image class="menu-img" :src="'/static/img/default.png'"></image>
            <text>{{ item.title }}</text>
          </view>
        </tn-list-cell>
      </view>
    </view>

    <!-- 自定义栏模块(结束) -->

    <!-- 按钮模块(开始) -->
    <view class="user-center-footer">
      <view class="me-btn logout-btn" v-if="token" @click="sign_out">退出登录</view>
      <view v-else class="me-btn login-btn" @click="toLogin">立即登录</view>
    </view>
    <!-- 按钮模块(结束) -->
    <tn-tabbar
        :value="tabbarIndex"
        :list="tabbarList"
        @change="switchTabbar"
        :animation="true"
        :safeAreaInsetBottom="true"
    ></tn-tabbar>
  </view>
</template>

<script>
  import tabbar from '@/libs/mixins/tabbar.js';

  export default {
    mixins: [tabbar],
    data() {
      return {
        tabbarIndex: 0,
        chartAble: false,
        cellList: [
                {
            title: this.$page_title("/regular_user/table") || '普通用户',
            auth: '/regular_user/table',
            url: '/pagesC/regular_user/table',
            icon: 'icon-yonghu',
          },
                    {
            title: this.$page_title("/community_users/table") || '社团用户',
            auth: '/community_users/table',
            url: '/pagesC/community_users/table',
            icon: 'icon-yonghu',
          },
                    {
            title: this.$page_title("/club_type/table") || '社团类型',
            auth: '/club_type/table',
            url: '/pagesC/club_type/table',
            icon: 'icon-yonghu',
          },
                    {
            title: this.$page_title("/club_information/table") || '社团信息',
            auth: '/club_information/table',
            url: '/pagesC/club_information/table',
            icon: 'icon-yonghu',
          },
                    {
            title: this.$page_title("/application_to_join_the_league/table") || '入团申请',
            auth: '/application_to_join_the_league/table',
            url: '/pagesC/application_to_join_the_league/table',
            icon: 'icon-yonghu',
          },
                    {
            title: this.$page_title("/club_activities/table") || '社团活动',
            auth: '/club_activities/table',
            url: '/pagesC/club_activities/table',
            icon: 'icon-yonghu',
          },
                    {
            title: this.$page_title("/activity_type/table") || '活动类型',
            auth: '/activity_type/table',
            url: '/pagesC/activity_type/table',
            icon: 'icon-yonghu',
          },
                    {
            title: this.$page_title("/registration_information/table") || '报名信息',
            auth: '/registration_information/table',
            url: '/pagesC/registration_information/table',
            icon: 'icon-yonghu',
          },
                    {
            title: this.$page_title("/check_in_information/table") || '签到信息',
            auth: '/check_in_information/table',
            url: '/pagesC/check_in_information/table',
            icon: 'icon-yonghu',
          },
                    {
            title: this.$page_title("/sign_off_information/table") || '签退信息',
            auth: '/sign_off_information/table',
            url: '/pagesC/sign_off_information/table',
            icon: 'icon-yonghu',
          },
                      ],
        msgSum: 0,
        msgList: [],
        messageInformListAll: [],
        my_home_page_auth_list: [
          "forum",
                                                                                                                                                          ],
      };
    },
    computed: {
      my_home_page_auth() {
        return this.my_home_page_auth_list.some(item =>
          this.$check_action('/' + item + '/list', 'get')
        );
      }
    },
    onLoad() {
          if (this.$check_option("/regular_user/table","figure")){
        this.chartAble = true
      }
            if (this.$check_option("/club_information/table","figure")){
        this.chartAble = true
      }
            if (this.$check_option("/club_activities/table","figure")){
        this.chartAble = true
      }
            if (this.$check_option("/registration_information/table","figure")){
        this.chartAble = true
      }
      },
    methods: {
      async getMessageInformList() {
        if(!this.userInfo.user_id) {
          return
        }
        if(this.userInfo.user_group == '管理员') {
          let list = await this.$get("~/api/message_inform/get_list",{type: '消息'})
          this.msgList = list.result.list
        }
        let listAll = await this.$get("~/api/message_inform/get_list?user_id=" + this.userInfo.user_id + "&like=0")
        this.messageInformListAll = [...listAll.result.list,...this.msgList]
        this.msgSum = 0
        this.messageInformListAll.forEach(item => {
          if(item.state == 1) {
            this.msgSum++
          }
        })
      },
      sign_out() {
        this.$store.dispatch('auth/logOut').then((res) => {
        this.$Router.replaceAll('/pagesB/account/login');
        });
      },
      toLogin() {
        this.$Router.replace('/pagesB/account/login');
      },
    },
    mounted() {
      for (let i = 0;i<this.tabbarList.length;i++){
        if (this.tabbarList[i].pagePath === "/pages/user/index") {
          this.tabbarIndex = i;
        }
      }
    },
    onShow() {
      this.getMessageInformList();
    },
  };
</script>

<style lang="scss" scoped>
.user-statistics {
  justify-content: space-around !important;
}
.user-sum {
  font-size: 24px;
  font-weight: 600;
}
</style>
