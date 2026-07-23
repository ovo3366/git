<template>
  <view id="page_statistics" class="page_user_center" :style="{ paddingTop: vuex_custom_bar_height + 'px' }">
    <tn-nav-bar>统计图</tn-nav-bar>
    <view class="warp">
      <view class="container">
        <view class="row justify-content-between">
          <view class="col-12 col-md-3">
            <view class="card_menu">
              <!-- 左侧边栏 -->
            </view>
          </view>
          <view class="col-12 col-md-9">
            <view class="card_addres">
              <view class="warp">
                <view class="container-fluid">
                  <view class="d-row-line">
                    <view class="title">数据统计中心</view>
                  </view>
                  <view class="d-row" style="height: 300px">
                      <view class="d-col" v-if="$check_figure('/regular_user/table')" :span="8">
                      <view class="card chart">
                            <h5 class="title">普通用户统计</h5>
                        <roseChat v-if="list_regular_user_1.length" id="list_regular_user_1" :list="list_regular_user_1" :title="'普通用户统计'"></roseChat>
                        <view v-if="!list_regular_user_1.length">普通用户统计没有符合条件的数据</view>
                          </view>
                    </view>
                        <view class="d-col" v-if="$check_figure('/club_information/table')" :span="8">
                      <view class="card chart">
                            <h5 class="title">社团信息统计</h5>
                        <roseChat v-if="list_club_information_2.length" id="list_club_information_2" :list="list_club_information_2" :title="'社团信息统计'"></roseChat>
                        <view v-if="!list_club_information_2.length">社团信息统计没有符合条件的数据</view>
                          </view>
                    </view>
                        <view class="d-col" v-if="$check_figure('/club_activities/table')" :span="8">
                      <view class="card chart">
                            <h5 class="title">社团活动统计</h5>
                        <roseChat v-if="list_club_activities_3.length" id="list_club_activities_3" :list="list_club_activities_3" :title="'社团活动统计'"></roseChat>
                        <view v-if="!list_club_activities_3.length">社团活动统计没有符合条件的数据</view>
                          </view>
                    </view>
                        <view class="d-col" v-if="$check_figure('/registration_information/table')" :span="8">
                      <view class="card chart">
                            <h5 class="title">报名信息统计</h5>
                        <dynamiclineChat v-if="line_obj_registration_information_4.values.length > 0" id="line_obj_registration_information_4" :vm="line_obj_registration_information_4" :title="'报名信息统计'">
                        </dynamiclineChat>
                        <view v-if="!line_obj_registration_information_4.values.length">报名信息统计没有符合条件的数据</view>
                          </view>
                    </view>
                    </view>
                </view>
              </view>
            </view>
          </view>
        </view>
      </view>
    </view>
  </view>
</template>

<script>
  import mixin from '@/libs/mixins/page.js';
    import roseChat from "./charts/roseChat";
    import dynamiclineChat from "./charts/dynamiclineChat";



  export default {
    mixins: [mixin],
    data() {
      return {
                list_regular_user_1: [],
                      list_club_information_2: [],
                      list_club_activities_3: [],
                      line_obj_registration_information_4:{
            names:[],
            xAxis: [],
            values:[]
          },
            };
    },
    mounted() {
    },
    methods: {

      async get_nickname(list, flag) {
        if (flag) {
          for (let i = 0; i < list.length; i++) {
            await this.$get('~/api/user/get_obj?user_id=' + list[i], null, (json) => {
              if (json.result) {
                list[i] = json.result.obj.nickname;
              }
            });
          }
        } else {
          for (let i = 0; i < list.length; i++) {
            await this.$get('~/api/user/get_obj?user_id=' + list[i].name, null, (json) => {
              if (json.result) {
                list[i].name = json.result.obj.nickname;
              }
            });
          }
        }
      },
        // 获取普通用户统计统计图数据
      get_list_regular_user_1() {
        let data = {};
                let flag = false;
                          this.$get("~/api/regular_user/list_group?groupby=user_gender", data, (json) => {
            if (json.result) {
              var list = json.result.list;
              this.list_regular_user_1 = list.map((o) => {
                return {
                            name: o[1],
                            value: o[0]
                };
              });
              if (flag){
                this.get_nickname(this.list_regular_user_1,false);
              }
            }
          });
        },
          // 获取社团信息统计统计图数据
      get_list_club_information_2() {
        let data = {};
                let flag = false;
                        let user_group = this.userGroup;
          let user_id = this.userInfo.user_id;
          if (user_group!='管理员'){
                      let sqlwhere = "(";
                                                                                                                                  if (user_group=="社团用户"){
            sqlwhere+= "community_users = " + user_id + " or ";
          }
                                                                                                                                  if (sqlwhere.length>1){
            sqlwhere = sqlwhere.substr(0,sqlwhere.length-4);
            sqlwhere += ")";
            data.sqlwhere = sqlwhere;
          }
                          }
                    this.$get("~/api/club_information/list_group?groupby=club_type", data, (json) => {
            if (json.result) {
              var list = json.result.list;
              this.list_club_information_2 = list.map((o) => {
                return {
                            name: o[1],
                            value: o[0]
                };
              });
              if (flag){
                this.get_nickname(this.list_club_information_2,false);
              }
            }
          });
        },
          // 获取社团活动统计统计图数据
      get_list_club_activities_3() {
        let data = {};
                let flag = false;
                        let user_group = this.userGroup;
          let user_id = this.userInfo.user_id;
          if (user_group!='管理员'){
                      let sqlwhere = "(";
                                                                                                                                                                                                                            if (user_group=="社团用户"){
            sqlwhere+= "community_users = " + user_id + " or ";
          }
                                                                                                    if (sqlwhere.length>1){
            sqlwhere = sqlwhere.substr(0,sqlwhere.length-4);
            sqlwhere += ")";
            data.sqlwhere = sqlwhere;
          }
                          }
                    this.$get("~/api/club_activities/list_group?groupby=activity_type", data, (json) => {
            if (json.result) {
              var list = json.result.list;
              this.list_club_activities_3 = list.map((o) => {
                return {
                            name: o[1],
                            value: o[0]
                };
              });
              if (flag){
                this.get_nickname(this.list_club_activities_3,false);
              }
            }
          });
        },
        // 获取报名信息统计统计折线图
    async get_list_registration_information_4() {
      const data = {};
          let user_group = this.userGroup;
      let user_id = this.userInfo.user_id;
      if (user_group!='管理员'){
              let sqlwhere = "(";
                                                                                                                                        if (user_group=="社团用户"){
                  sqlwhere+= "community_users = " + user_id + " or ";
                }
                                                                              if (user_group=="普通用户"){
                  sqlwhere+= "regular_user = " + user_id + " or ";
                }
                                                                                                                                                            if (sqlwhere.length>1){
              sqlwhere = sqlwhere.substr(0,sqlwhere.length-4);
              sqlwhere += ")";
              data.sqlwhere = sqlwhere;
            }
            }
          // 获取 names
      const namesJson = await this.$get("~/api/registration_information/get_list?groupby=activity_type", data)
      let name_list = [];
      if (namesJson && namesJson.result) {
        name_list = namesJson.result.list.map(i => i.activity_type);
        if (!this.line_obj_registration_information_4.names || this.line_obj_registration_information_4.names.length === 0) {
              this.line_obj_registration_information_4.names = name_list
            }
      }
      // 获取 xAxis
      const xJson = await this.$get("~/api/registration_information/get_list?groupby=registration_date", data);
      let aAxis_list = [];
      if (xJson && xJson.result) {
        if (!this.line_obj_registration_information_4.xAxis || this.line_obj_registration_information_4.xAxis.length === 0) {
              aAxis_list = xJson.result.list.map(i => this.$toTime(i.registration_date, "yyyy-MM-dd"));
          this.line_obj_registration_information_4.xAxis = aAxis_list;
            }
      }
      // 计算 values
      const v1 = 'activity_type';
      const v2 = 'registration_date';
      let field = '';
          field = 'number_of_registrations';
          const resultList = [];
      for (let i = 0; i < aAxis_list.length; i++) {
        const row = [];
        for (let j = 0; j < name_list.length; j++) {
          const payload = { [v1]: name_list[j], [v2]: aAxis_list[i] };
              if (user_group!='管理员'){
                let sqlwhere = "(";
                                                                                              if (user_group=="社团用户"){
            sqlwhere+= "community_users = " + user_id + " or ";
          }
                                                    if (user_group=="普通用户"){
            sqlwhere+= "regular_user = " + user_id + " or ";
          }
                                                                                                          if (sqlwhere.length>1){
            sqlwhere = sqlwhere.substr(0,sqlwhere.length-4);
            sqlwhere += ")";
            payload.sqlwhere = sqlwhere;
          }
                }
              const sumJson = await this.$get("~/api/registration_information/sum?field="+field, payload);
          row[j] = (sumJson && sumJson.result) ? sumJson.result : 0;
        }
        resultList.push(row);
      }
      this.line_obj_registration_information_4.values = resultList;
      this.line_obj_registration_information_4 = { ...this.line_obj_registration_information_4 };
    },
      },
    created() {
        // 执行普通用户统计数据获取
      this.get_list_regular_user_1();
          // 执行社团信息统计数据获取
      this.get_list_club_information_2();
          // 执行社团活动统计数据获取
      this.get_list_club_activities_3();
          // 执行报名信息统计数据获取
      this.get_list_registration_information_4();
      },
    components: {
        roseChat,
        dynamiclineChat,
    },
  };
</script>
<style lang="scss" scoped>
  @import 'styles/pagesA/index.scss';
</style>
