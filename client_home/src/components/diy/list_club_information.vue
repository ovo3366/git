<template>
  <view class="cp-list-wrap">
    <!-- 视图 -->
    <view class="cp-list-item" v-for="(o, i) in list" :key="i">
        <view class="item-row  diy-main-title " v-if="1 && $check_index_field('get', 'organization_name', '/club_information/list')">
        <view class="label" v-if="true">
          <span>社团名称</span>
        </view>
            <view class="value text">
                      <span>{{ o['organization_name'] }}</span>
                  </view>
          </view>
          <view class="item-row  diy-tag-type " v-if="1 && $check_index_field('get', 'club_type', '/club_information/list')">
        <view class="label" v-if="true">
          <span>社团类型</span>
        </view>
            <view class="value text">
                      <span>{{ o['club_type'] }}</span>
                  </view>
          </view>
          <view class="item-row diy-image " v-if="1 && $check_index_field('get', 'cover_image', '/club_information/list')">
        <view class="label" v-if=" false">
          <span>封面图片</span>
        </view>
            <view class="value">
          <image :src="$fullImgUrl(o['cover_image']) || '/static/img/default.png'" mode="scaleToFill" />
        </view>
          </view>
          <view class="item-row  " v-if="0 && $check_index_field('get', 'community_users', '/club_information/list')">
        <view class="label" v-if="true">
          <span>社团用户</span>
        </view>
            <view class="value time">
		  <image class="diy-create-avatar" :src="$fullImgUrl(get_user_community_users(o['community_users']).avatar) || '/static/img/default.png'" mode="scaleToFill" />
          <span>{{ get_user_community_users(o['community_users']).nickname }}</span>
        </view>
          </view>
          <view class="item-row  diy-list-time " v-if="1 && $check_index_field('get', 'date_of_establishment', '/club_information/list')">
        <view class="label" v-if="true">
          <span>成立日期</span>
        </view>
            <view class="value time">
                      <span>{{ $toTime(o['date_of_establishment'], 'yyyy-MM-dd') }}</span>
                  </view>
          </view>
          <view class="item-row  " v-if="0 && $check_index_field('get', 'new_requirements', '/club_information/list')">
        <view class="label" v-if="true">
          <span>招新要求</span>
        </view>
            <view class="value text">
                      <span>{{ o['new_requirements'] }}</span>
                  </view>
          </view>
          <view class="item-row  " v-if="0 && $check_index_field('get', 'community_profile', '/club_information/list')">
        <view class="label" v-if="true">
          <span>社团简介</span>
        </view>
            <view class="value text">
                      <span>{{ o['community_profile'] }}</span>
                  </view>
          </view>
        <view class="content">
        <view class="item-row">
          <view class="value">
            <text class="icon iconfont icon-dianzan"></text>
            <text class="text">{{ o['praise_len'] }}</text>
          </view>
        </view>
      </view>

      <view class="item-row">
        <view class="create_time_block value number">
          <span>{{ $toTime(o.create_time, 'yyyy-MM-dd hh:mm:ss') }}</span>
        </view>
      </view>

      <view class="me-btn btn-see" @click="toDetails(o)"
        >查看详情</view
      >
    </view>
    <!-- /视图 -->
  </view>
</template>

<script>
export default {
  props: {
    list: {
      type: Array,
      default: function () {
        return [];
      },
    },
  },
  data() {
    return {
              // 用户列表
      list_user_community_users: [],
            };
  },
  methods: {
    toDetails(o){
          this.$navTo('/pagesC/club_information/details?club_information_id=' + o['club_information_id'])
    },
            /**
     * 获取社团用户用户列表
     */
    async get_list_user_community_users() {
      var json = await this.$get('/user/get_list', {
        user_group: '社团用户'
      });
      if(json.result && json.result.list){
        this.list_user_community_users = json.result.list;
      }
      else if(json.error){
        console.error(json.error);
      }
    },
    get_user_community_users(id){
      let obj = this.list_user_community_users;
      let ret = {nickname: "未知用户", avatar: ""};
      for(let i=0;i<obj.length;i++){
        if(obj[i].user_id==id){
          ret = obj[i];
        }
      }
      return ret;
    },
          },
  created() {
            this.get_list_user_community_users();
          },
};
</script>

<style lang="scss" scoped>
</style>